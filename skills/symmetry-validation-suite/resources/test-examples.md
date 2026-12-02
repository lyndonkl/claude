# Symmetry validation test examples

These are runnable **model-consistency** adapters, not proof that a task has the proposed
symmetry. First save the runnable block from the [canonical auditor template](../../model-equivariance-auditor/resources/test-templates.md)
as `equivariance_audit.py` in the consumer project. Save the block below alongside it as
`symmetry_examples.py`. Python and PyTorch are required; there are no implicit NumPy/SciPy
imports. Supply actual models and representative tensors before calling the functions.

## Contents

- [Execution and evidence contract](#execution-and-evidence-contract)
- [Runnable adapters](#runnable-adapters)
- [Task evidence and interpretation](#task-evidence-and-interpretation)

## Execution and evidence contract

- C4: square images and invariant real-valued logits/probabilities, not hard labels.
- SO(3): positions and vector outputs with final dimension3; identical rotations on both sides.
- Graphs: node features and edge indices both relabeled; graph-level invariant tensor output.
  Additional edge features, masks or batch assignments need a tested extension, not omission.
- E(3): direct force-output models receive positions and atom types; translations leave forces
  unchanged, rotations/reflections act on polar force vectors. If forces are computed by
  autograd from energy, supply a separately tested wrapper that enables gradients locally.
- Models and floating-point inputs must share dtype/device; callbacks preserve input state.
  Counts are positive integers; no empty run is PASS. The canonical helpers restore eval flags,
  reject nonfinite or malformed outputs, preserve failures and report undefined relative error as null.
- Default tolerances below are example starting points, not universal acceptance criteria.
  Replace them using units, dtype and controls; record seeds and actual inputs in the report.

## Runnable adapters

```python
import torch
from equivariance_audit import (
    audit_equivariance, audit_invariance, sample_so3, rotate,
    evaluation_mode, _validate, _compare, _result,
)


def test_c4_invariance(model, images, *, atol=1e-6, rtol=1e-5):
    """All four C4 actions on one representative image batch."""
    if images.ndim != 4 or images.shape[-2] != images.shape[-1] or images.numel() == 0:
        raise ValueError("provide a nonempty square [B,C,H,W] image batch")
    rotations = iter(range(4))
    return audit_invariance(
        model, lambda: images, lambda x: next(rotations),
        lambda x, k: torch.rot90(x, k, dims=(-2, -1)),
        n_samples=1, n_transforms=4, atol=atol, rtol=rtol,
    )


def test_so3_equivariance(model, points, *, n_tests=50, atol=1e-6, rtol=1e-5):
    """The model returns polar or axial vectors; SO(3) acts the same on both."""
    if points.ndim != 3 or points.shape[-1] != 3 or points.numel() == 0:
        raise ValueError("provide nonempty [B,N,3] points")
    return audit_equivariance(
        model, lambda: points, sample_so3, rotate, rotate,
        n_samples=1, n_transforms=n_tests, atol=atol, rtol=rtol,
    )


def permute_graph(node_features, edge_index, perm):
    """perm[new_index] = old_index; edge endpoints need the inverse map."""
    return node_features[perm], torch.argsort(perm)[edge_index]


def test_permutation_invariance(model, node_features, edge_index, *,
                                n_tests=100, atol=1e-6, rtol=1e-5):
    _validate(1, n_tests, atol, rtol)
    if node_features.ndim != 2 or node_features.numel() == 0:
        raise ValueError("provide nonempty [N,F] node features")
    if (edge_index.ndim != 2 or edge_index.shape[0] != 2 or
            edge_index.dtype != torch.long or edge_index.device != node_features.device):
        raise ValueError("edge_index must be [2,E] long on the feature device")
    n = node_features.shape[0]
    if edge_index.numel() and (edge_index.min() < 0 or edge_index.max() >= n):
        raise ValueError("edge endpoint outside node range")
    records = []
    try:
        with evaluation_mode(model), torch.no_grad():
            for _ in range(n_tests):
                perm = torch.randperm(n, device=node_features.device)
                features, edges = permute_graph(node_features.clone(), edge_index.clone(), perm)
                expected = model(node_features.clone(), edge_index.clone())
                actual = model(features, edges)
                records.append(_compare(actual, expected, atol, rtol))
    except Exception as exc:
        return _result(records, n_tests, f"{type(exc).__name__}: {exc}")
    return _result(records, n_tests)


def test_e3_force_equivariance(model, positions, atom_types, *, n_tests=50,
                               translation_bound=10.0, atol=1e-6, rtol=1e-5):
    """Finite sampled O(3) actions plus bounded translations, not uniform E(3)."""
    if positions.ndim != 3 or positions.shape[-1] != 3 or positions.numel() == 0:
        raise ValueError("provide nonempty [B,N,3] positions")
    if atom_types.shape != positions.shape[:-1] or atom_types.device != positions.device:
        raise ValueError("atom_types must match [B,N] and device")
    if (isinstance(translation_bound, bool) or
            not isinstance(translation_bound, (int, float)) or
            not 0 < translation_bound < float('inf')):
        raise ValueError("translation_bound must be finite and positive")

    class WithAtoms(torch.nn.Module):
        def __init__(self):
            super().__init__()
            self.inner = model
        def forward(self, x):
            return self.inner(x, atom_types.clone())

    wrapped = WithAtoms()
    base = dict(n_samples=1, n_transforms=n_tests, atol=atol, rtol=rtol)
    reflection = torch.diag(positions.new_tensor([1., 1., -1.]))
    return {
        "rotation": audit_equivariance(wrapped, lambda: positions, sample_so3,
                                        rotate, rotate, **base),
        "translation": audit_invariance(
            wrapped, lambda: positions,
            lambda x: (2 * torch.rand(1, 1, 3, dtype=x.dtype, device=x.device) - 1) * translation_bound,
            lambda x, t: x + t, **base),
        "reflection": audit_equivariance(wrapped, lambda: positions, lambda x: reflection,
                                          rotate, rotate, **base),
    }


def test_group_axioms(sample_element, compose, inverse, identity, is_valid_element,
                       equivalent, *, n_tests=100):
    """Callbacks must return booleans for membership/equivalence.

    Tests sampled implementations, not a mathematical proof. `equivalent` handles
    the actual group representation (matrix, tuple, etc.) and numerical tolerance.
    """
    if type(n_tests) is not int or n_tests <= 0:
        raise ValueError("n_tests must be a positive integer")
    records = []
    completed = 0
    error = None
    try:
        for _ in range(n_tests):
            checks = {}
            records.append(checks)
            a, b, c = sample_element(), sample_element(), sample_element()
            checks["closure"] = all(is_valid_element(g) for g in (identity, a, b, c, compose(a, b), inverse(a)))
            checks["associativity"] = equivalent(compose(compose(a, b), c), compose(a, compose(b, c)))
            checks["identity"] = equivalent(compose(a, identity), a) and equivalent(compose(identity, a), a)
            checks["inverse"] = equivalent(compose(a, inverse(a)), identity) and equivalent(compose(inverse(a), a), identity)
            completed += 1
    except Exception as exc:
        error = f"{type(exc).__name__}: {exc}"
    failed = any(not all(record.values()) for record in records)
    status = "FAIL" if failed else "ERROR" if error else "PASS"
    return {"status": status, "n_tests": completed, "attempted_tests": len(records),
            "requested_tests": n_tests, "checks": records, "error": error,
            "scope": "sampled implementation checks, not group proof"}

```

## Task evidence and interpretation

Use the same shared-action comparisons on a **trusted task oracle** when one is available,
with its provenance and domain stated. For independent target pairs, compare the observed
transformed label with the declared action on the original label; do not construct both labels
from the proposed action and call that independent validation. Missing oracle/labels → task
NOT_RUN. Model-only results retain the label “model consistency.”

For example, a constant model passes reflection invariance even for the task target(x) = x
on scalar inputs, whose correct reflection output is −target(x). An invariant-label hypothesis
is therefore wrong despite that model PASS. Conversely, a non-equivariant model can fail a
valid task relation. Report these tracks separately.

PASS means all completed requested checks met stated tolerances, not “exact symmetry proven.”
FAIL preserves an observed discrepancy. ERROR identifies execution or contract problems.
NOT_RUN identifies absent evidence or skipped checks. No unexecuted sample output is an
observed result. Record identity, boundary cases, worst errors, omitted actions and incomplete
counts alongside summary statistics. Diagnose preprocessing, padding, dtype/device, stochastic
operations and incorrect target actions before recommending architecture changes.
