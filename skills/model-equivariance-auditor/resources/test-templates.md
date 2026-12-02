# Equivariance test code templates

The complete code block below is runnable with Python and PyTorch; save it as
`equivariance_audit.py` in the consumer project and run `python equivariance_audit.py`.
It includes a passing SO(3) example. It is a template for real floating-point,
single-tensor inputs and outputs, not an installed CLI or a universal model adapter.
For tuples, graphs, masks, discrete features or multiple outputs, supply a tested wrapper
that preserves every relevant representation; do not silently drop components.

## Contents

- [Before running](#before-running)
- [Runnable helpers and SO(3) example](#runnable-helpers-and-so3-example)
- [Local layer fixtures](#local-layer-fixtures)
- [Gradient contract](#gradient-contract)
- [Integration](#integration)

## Before running

- Supply `sample_input()`, `sample_transform(x)`, `transform_input(x, T)` and
  `transform_output(y, T)`. The same group element must drive both sides.
- Put the **model and floating-point inputs** on matching dtype/device before auditing.
  Use a disposable model copy for conversion; never cast only the inputs to float64.
  Keep discrete indices at their required dtype. The helpers do not convert model weights.
- Seed PyTorch and any other RNG your callbacks use. Record seeds, library versions,
  checkpoint, input domain, group action, dtype/device, counts and tolerances.
- Callbacks must not mutate model state. Eval-mode flags are restored and gradient tests
  use `autograd.grad`, which does not accumulate parameter `.grad`; custom stateful
  operations still need a disposable copy. Training-mode stochastic behavior requires a
  separate test with explicitly coupled random draws and state handling.
- Each comparison requires finite, same-shaped outputs and uses the elementwise criterion
  `abs(actual - expected) <= atol + rtol * abs(expected)`. Norm-based absolute and relative
  errors are diagnostics; relative norm error is `null` when the reference norm is zero.
  Agree tolerances against a known-good implementation and the intended numerical scale.
- `ERROR` means execution/contract failure, not proof the model violates its symmetry.
  `NOT_RUN` means missing evidence. Neither counts as passing. The result retains completed
  and requested test counts. A measured failure remains `FAIL` even if a later attempt
  errors; the error field and incomplete count remain visible. Invalid counts/tolerances
  raise before a run can begin.

## Runnable helpers and SO(3) example

```python
"""Tensor-in/tensor-out audit helpers. Run this file for a deterministic example."""
from contextlib import contextmanager
import math
from statistics import mean
import torch


@contextmanager
def evaluation_mode(model):
    # Preserve mixed training flags; do not change device, dtype, or parameter grads.
    flags = [(module, module.training) for module in model.modules()]
    try:
        model.eval()
        yield
    finally:
        for module, training in flags:
            module.training = training


def _validate(n_samples, n_transforms, atol, rtol):
    for value in (n_samples, n_transforms):
        if type(value) is not int or value <= 0:
            raise ValueError("sample and transform counts must be positive integers")
    for value in (atol, rtol):
        if isinstance(value, bool) or not math.isfinite(value) or value < 0:
            raise ValueError("tolerances must be finite and nonnegative")


def _compare(actual, expected, atol, rtol):
    if not isinstance(actual, torch.Tensor) or not isinstance(expected, torch.Tensor):
        raise TypeError("provide tensor outputs or a representation-aware adapter")
    if actual.shape != expected.shape or actual.numel() == 0:
        raise ValueError("outputs must have the same nonempty shape")
    if actual.dtype != expected.dtype or actual.device != expected.device:
        raise ValueError("outputs must have matching dtype and device")
    if not actual.is_floating_point() or not expected.is_floating_point():
        raise TypeError("this template requires real floating-point tensors")
    if not torch.isfinite(actual).all() or not torch.isfinite(expected).all():
        raise ValueError("nonfinite output cannot be audited")
    difference = (actual.detach().double() - expected.detach().double()).norm().item()
    scale = expected.detach().double().norm().item()
    # Relative error is undefined at zero reference norm; it is not a fake zero.
    relative = difference / scale if scale > 0 else None
    return {"absolute": difference, "relative": relative,
            "passed": bool(torch.allclose(actual, expected, atol=atol, rtol=rtol))}


def _result(records, requested, error=None):
    relative = [r["relative"] for r in records if r["relative"] is not None]
    absolute = [r["absolute"] for r in records]
    status = ("FAIL" if any(not r["passed"] for r in records) else
              "ERROR" if error else "NOT_RUN" if not records else "PASS")
    return {"status": status, "passed": status == "PASS", "n_tests": len(records),
            "requested_tests": requested, "error": error,
            "mean_absolute_error": mean(absolute) if absolute else None,
            "max_absolute_error": max(absolute) if absolute else None,
            "mean_relative_error": mean(relative) if relative else None,
            "max_relative_error": max(relative) if relative else None,
            "relative_undefined_count": len(records) - len(relative)}


def audit_equivariance(model, sample_input, sample_transform, transform_input,
                       transform_output, *, n_samples=10, n_transforms=10,
                       atol=1e-6, rtol=1e-5):
    """Callbacks: sample_input()->x, sample_transform(x)->T, action(tensor,T).

    Prepare model, input and transformation dtype/device consistently before calling.
    Each transformed pair uses the same sample and the same group element.
    """
    _validate(n_samples, n_transforms, atol, rtol)
    records = []
    requested = n_samples * n_transforms
    try:
        with evaluation_mode(model), torch.no_grad():
            for _ in range(n_samples):
                x = sample_input().detach().clone()
                for _ in range(n_transforms):
                    transform = sample_transform(x)
                    original = model(x.clone())
                    actual = model(transform_input(x.clone(), transform))
                    expected = transform_output(original, transform)
                    records.append(_compare(actual, expected, atol, rtol))
    except Exception as exc:
        return _result(records, requested, f"{type(exc).__name__}: {exc}")
    return _result(records, requested)


def audit_invariance(model, sample_input, sample_transform, transform_input, **kwargs):
    return audit_equivariance(model, sample_input, sample_transform, transform_input,
                              lambda output, transform: output, **kwargs)


def audit_layers(cases, **kwargs):
    """Each named case supplies its local activation sampler and representation actions.

    Missing fixtures are NOT_RUN; exceptions are ERROR, never successful zero tests.
    No traversal assumes the raw network input is valid for every submodule.
    """
    results = {}
    for case in cases:
        name = case["name"]
        if name in results:
            raise ValueError(f"duplicate layer case: {name}")
        required = ("model", "sample_input", "sample_transform", "transform_input",
                    "transform_output")
        missing = [key for key in required if key not in case]
        if missing:
            result = _result([], None)
            result["reason"] = "Missing local fixture: " + ", ".join(missing)
        else:
            result = audit_equivariance(**{key: case[key] for key in required}, **kwargs)
        results[name] = result
    return results


def audit_gradients(model, sample_input, sample_transform, transform_input,
                    transform_gradient, loss_fn, *, n_samples=10, n_transforms=10,
                    atol=1e-6, rtol=1e-5):
    """Audit input gradients of a differentiable invariant scalar objective.

    For x' = A x + b, the expected gradient action is A^{-T}, not the affine
    input action. Orthogonal A uses A itself; translations do not shift gradients.
    This is not a general parameter-gradient or training-mode certification.
    """
    _validate(n_samples, n_transforms, atol, rtol)
    records = []
    requested = n_samples * n_transforms
    try:
        with evaluation_mode(model), torch.enable_grad():
            for _ in range(n_samples):
                x = sample_input().detach().clone()
                for _ in range(n_transforms):
                    transform = sample_transform(x)
                    x1 = x.detach().clone().requires_grad_(True)
                    x2 = transform_input(x.detach().clone(), transform).detach().requires_grad_(True)
                    loss1, loss2 = loss_fn(model(x1)), loss_fn(model(x2))
                    if loss1.ndim != 0 or loss2.ndim != 0:
                        raise ValueError("loss_fn must return a scalar tensor")
                    if not _compare(loss2, loss1, atol, rtol)["passed"]:
                        raise ValueError("objective is not invariant on this pair; gradient test inapplicable")
                    grad1, = torch.autograd.grad(loss1, x1)
                    grad2, = torch.autograd.grad(loss2, x2)
                    records.append(_compare(grad2, transform_gradient(grad1, transform), atol, rtol))
    except Exception as exc:
        return _result(records, requested, f"{type(exc).__name__}: {exc}")
    return _result(records, requested)


def overall_status(results):
    # Call with every planned test, including explicit NOT_RUN records.
    results = list(results)
    if any(r["status"] == "FAIL" for r in results):
        return "FAIL"
    if not results or any(r["status"] != "PASS" for r in results):
        return "NEEDS_ATTENTION"
    return "PASS"


def sample_so3(x):
    # A normalized isotropic Gaussian quaternion samples Haar-uniform SO(3).
    q = torch.randn(4, dtype=x.dtype, device=x.device)
    while q.norm() == 0:
        q = torch.randn(4, dtype=x.dtype, device=x.device)
    w, a, b, c = q / q.norm()
    return torch.stack((
        1-2*(b*b+c*c), 2*(a*b-c*w), 2*(a*c+b*w),
        2*(a*b+c*w), 1-2*(a*a+c*c), 2*(b*c-a*w),
        2*(a*c-b*w), 2*(b*c+a*w), 1-2*(a*a+b*b))).reshape(3, 3)


def rotate(x, rotation):
    return x @ rotation.T


if __name__ == "__main__":
    torch.manual_seed(7)

    class SquaredNorm(torch.nn.Module):
        def forward(self, x):
            return x.square().sum(dim=-1)

    sample = lambda: torch.randn(2, 5, 3, dtype=torch.float64)
    invariant = audit_invariance(SquaredNorm(), sample, sample_so3, rotate)
    equivariant = audit_equivariance(torch.nn.Identity(), sample, sample_so3, rotate, rotate)
    gradients = audit_gradients(SquaredNorm(), sample, sample_so3, rotate, rotate,
                                lambda output: output.sum())
    print({"invariance": invariant, "equivariance": equivariant, "gradients": gradients})
    assert overall_status([invariant, equivariant, gradients]) == "PASS"
```

## Local layer fixtures

Pass an explicit case for each selected layer to `audit_layers`: `name`, `model` (the
layer or a wrapper), `sample_input`, `sample_transform`, `transform_input`, and
`transform_output`. The input sampler supplies **that layer's input activations**, captured
from representative upstream passes or generated from its documented feature shape.
The two actions describe its local input/output representations, not necessarily the
network's original action. A layer that changes width needs different input/output actions.
Reuse the exact group element, including for repeated calls to a shared module.

Do not pass raw network input to every module. Record selected and omitted layers and
why each omitted layer is untested. An empty case list is no evidence; pass the complete
planned result list to `overall_status` so an omitted required test cannot disappear.
For e3nn models, its representation-aware `equivariance_error`/`assert_equivariant` helpers
may be preferable to a custom wrapper.

## Gradient contract

The gradient helper tests input gradients of the **same input pair** under a differentiable
invariant scalar objective: `L(f(Tx)) = L(f(x))`. For supervised losses, transform targets
consistently in a caller adapter. An arbitrary coordinate sum of vector outputs usually
is not invariant and cannot support this test. The helper checks the scalar losses before
comparing gradients; the caller must also justify invariance over the intended domain.

For an invertible affine action `x' = A x + b`, input gradients transform by `A^{-T}`.
Rotations and permutations are orthogonal, so their linear action also applies to gradients.
Translations do not translate a gradient vector. General nonlinear actions need the
appropriate inverse-transpose Jacobian and a separate validated adapter. This test does not
certify every parameter gradient, nondifferentiable point, or stochastic training path.
Use autograd's gradient checks separately when testing a custom backward implementation.

## Integration

Import the saved helpers into the consumer's test module and assert `result["status"] ==
"PASS"` for each required test. Use known invariant/equivariant positive controls and a
known violating negative control. Assert `overall_status([]) == "NEEDS_ATTENTION"` and
that failed layer execution never passes. The runnable example is a fixture demonstration,
not a model-specific audit; replace its samplers/actions with the actual specification.

Primary references: [PyTorch allclose](https://docs.pytorch.org/docs/stable/generated/torch.allclose.html),
[PyTorch autograd.grad](https://docs.pytorch.org/docs/stable/generated/torch.autograd.grad.html),
[e3nn testing helpers](https://docs.e3nn.org/en/stable/api/util/test.html).
