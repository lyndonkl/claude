---
name: model-equivariance-auditor
description: Verifies that implemented neural network models correctly respect their intended symmetries through systematic equivariance testing, layer-wise isolation, and gradient analysis. Use when testing model equivariance, debugging symmetry bugs, verifying implementation correctness, checking if a model is actually equivariant, or diagnosing why an equivariant model isn't working.
---

# Model Equivariance Auditor

Even with equivariant libraries, implementation bugs can break equivariance. A model that claims equivariance but lacks it will train poorly and give inconsistent predictions. Catching these bugs early saves significant debugging time.

## Workflow

Copy this checklist and track your progress:

```
Equivariance Audit Progress:
- [ ] Step 1: Gather model and symmetry specification
- [ ] Step 2: Run numerical equivariance tests
- [ ] Step 3: Test individual layers
- [ ] Step 4: Check gradient equivariance
- [ ] Step 5: Identify and diagnose failures
- [ ] Step 6: Document audit results
```

**Step 1: Gather model and symmetry specification**

Collect: the implemented model, the intended symmetry group, whether each output should be invariant or equivariant, the transformation functions for input and output spaces. Review the architecture specification from design phase. Clarify ambiguities with user before testing.

**Step 2: Run numerical equivariance tests**

Execute end-to-end equivariance tests using [Test Implementation](#test-implementation). For invariance compare f(T(x)) with f(x); for equivariance compare f(T(x)) with T'(f(x)), using the combined absolute/relative criterion below. Use multiple random inputs and transformations. Record error statistics. See [Error Interpretation](#error-interpretation) for thresholds. For ready-to-use test code, see [Test Code Templates](./resources/test-templates.md).

**Step 3: Test individual layers**

If end-to-end test fails, isolate the problem by testing layers individually. For each selected layer, supply its local activations and input/output representations, then test it in isolation. This identifies which layer breaks equivariance. Use [Layer-wise Testing](#layer-wise-testing) protocol. Check nonlinearities, normalizations, and custom operations especially carefully.

**Step 4: Check gradient equivariance**

Verify that gradients also respect equivariance (important for training). Compute gradients at x and T(x). Check that gradients transform appropriately. Gradient bugs can cause training to "unlearn" equivariance. See [Gradient Testing](#gradient-testing).

**Step 5: Identify and diagnose failures**

If tests fail, use [Common Failure Modes](#common-failure-modes) to diagnose. Check: non-equivariant nonlinearities, batch normalization issues, incorrect output transformation, numerical precision problems, implementation bugs in custom layers. Provide specific fix recommendations. For step-by-step troubleshooting, consult [Debugging Guide](./resources/debugging.md).

**Step 6: Document audit results**

Create audit report using [Output Template](#output-template). Include each test's status, completed count, error magnitudes, identified issues and recommendations. Distinguish errors consistent with numerical precision, accepted approximation and violations of the stated tolerance. A finite numerical audit does not prove exact equivariance. For detailed audit methodology, see [Methodology Details](./resources/methodology.md). Quality criteria for this output are defined in [Quality Rubric](./resources/evaluators/rubric_audit.json).

## Test Implementation

Use the complete [runnable PyTorch template](resources/test-templates.md), including its
SO(3) positive controls. Supply input and transformation samplers explicitly; there is no
universal `sample_random_transform`. For equivariance, pair the same input and group
element on both sides of `f(Tx) ≈ T′f(x)`. For invariance, the output action is identity.

Before executing, confirm that code/checkpoint, representative inputs, group actions,
applicable loss and local representations are available. If only an architecture description
is supplied, return `NOT_RUN` with the missing requirements; do not produce numerical
results. Prepare model and inputs on compatible dtype/device and record reproducibility
settings. Run on a disposable copy if custom operations may mutate state.

## Layer-wise Testing

Test selected layers with **local input activations and local representation actions**.
Capture representative activations from the preceding layers or generate fixtures from the
layer's documented input contract. Do not feed every module the raw network input, and do
not assume hidden features transform like coordinates. Use the explicit `audit_layers`
case interface in the template; missing fixtures are `NOT_RUN`, exceptions are `ERROR`.

A layer's output may have different dimensions or irreducible representations from its
input. For shared modules, distinguish invocation sites. Report which layers were tested
and which were not. A forward-prefix comparison identifies where a discrepancy appears;
it is not proof that the last layer itself is the cause.

| Layer Type | What to Check |
|------------|---------------|
| Convolution | Kernel, discretization and boundary behavior under the stated group |
| Nonlinearity | Compatibility with scalar/vector/tensor representation |
| Normalization | Statistics, axes and affine terms preserve that representation |
| Pooling | Correct aggregation and intended output action |
| Linear | Weight sharing or intertwining constraints |
| Attention | Permutation action, masks and position encodings |

## Gradient Testing

Use `audit_gradients` from the same template for a differentiable **invariant scalar
objective**, comparing gradients at the same `x` and `T(x)`. State and check the loss
invariance assumption; transform supervised targets when required. For `T(x) = A x + b`,
the gradient action is `A^{-T}`, so only orthogonal actions reuse the linear input action;
translations never add an offset to gradients. Other actions need a justified Jacobian
adapter. Missing loss/action definitions make the test `NOT_RUN`.

The helper runs in evaluation mode with autograd enabled, restores mode
flags, and does not accumulate parameter gradients. This tests input-gradient consistency
for the specified objective; it does not certify all backward implementations or training
behavior. Test custom backward code and stochastic training separately.

## Error Interpretation

### Tolerances and verdicts

Choose and record `atol` and `rtol` for the actual dtype, device, representation,
interpolation, output scale and known-good reference. A fixed error band cannot certify
all models. The template uses `abs(actual - expected) <= atol + rtol * abs(expected)`
elementwise, so near-zero reference outputs can pass an appropriate absolute tolerance.
It separately reports norm errors; relative norm error is undefined for a zero reference.

Use `PASS` for completed tests within tolerance, `FAIL` for measured violations, `ERROR`
for execution/contract failures, and `NOT_RUN` for missing evidence. Never report zero
error for untested layers. Overall verdict is `NEEDS_ATTENTION` if any required test is
unavailable; a measured failure remains `FAIL`. Report exact tested counts and omissions.
Finite samples support a bounded empirical claim, not a proof of exact equivariance.

## Common Failure Modes

### 1. Non-Equivariant Nonlinearity

**Symptom**: Error increases after nonlinearity layers
**Cause**: A coordinatewise nonlinearity does not commute with the specified representation (for example, ReLU on rotating vector coordinates).
**Fix**: Use compatible gated/norm-based nonlinearities or scalar channels; coordinatewise ReLU can still be valid for permutation actions.

### 2. Batch Normalization Breaking Equivariance

**Symptom**: Error varies with batch composition
**Cause**: BN computes different stats for different orientations
**Fix**: Use normalization justified for the actual representations; generic LayerNorm or GroupNorm is not automatically rotation-equivariant. For e3nn features, consider its irrep-aware batch norm.

### 3. Incorrect Output Transformation

**Symptom**: Test fails even for identity transform
**Cause**: output_transform doesn't match model output type
**Fix**: Verify output transformation matches layer output representation

### 4. Numerical Precision Issues

**Symptom**: Small but non-zero error everywhere
**Cause**: Floating point accumulation, interpolation
**Fix**: Use float64 for testing, accept small tolerance

### 5. Custom Layer Bug

**Symptom**: Error isolated to specific layer
**Cause**: Implementation error in custom equivariant layer
**Fix**: Review layer implementation against equivariance constraints

### 6. Padding/Boundary Effects

**Symptom**: Error higher near edges
**Cause**: Padding doesn't respect symmetry
**Fix**: Match boundary handling to the intended group and domain; circular padding is appropriate for periodic translations, not a general rotation fix.

## Output Template

```
MODEL EQUIVARIANCE AUDIT REPORT
===============================

Model: [Model name/description]
Intended Symmetry: [Group]
Symmetry Type: [Invariant/Equivariant]

END-TO-END TESTS:
-----------------
Test samples: [N]
Transformations tested: [M]
Checkpoint, versions, seed, dtype/device: [details]
Absolute/relative tolerances and rationale: [details]
Required tests not run and reason: [list]

Invariance/Equivariance Error:
- Mean absolute: [value]
- Max absolute: [value]
- Mean relative: [value]
- Max relative: [value]
- RESULT: [PASS/FAIL/ERROR/NOT_RUN]

LAYER-WISE ANALYSIS:
--------------------
[For each layer]
- Layer: [name]
- Error: [value]
- Result: [PASS/FAIL/ERROR/NOT_RUN]

GRADIENT TEST:
--------------
- Gradient equivariance error: [value]
- RESULT: [PASS/FAIL/ERROR/NOT_RUN]

IDENTIFIED ISSUES:
------------------
1. [Issue description]
   - Location: [layer/component]
   - Severity: [High/Medium/Low]
   - Recommended fix: [description]

OVERALL VERDICT: [PASS/FAIL/NEEDS_ATTENTION]

Recommendations:
- [List of actions needed]
```
