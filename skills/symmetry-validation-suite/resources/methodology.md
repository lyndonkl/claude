# Symmetry Validation Methodology

## Why Validate Symmetries?

Assuming wrong symmetries hurts models:
- **Over-constraining**: Too much symmetry limits expressiveness
- **Under-constraining**: Missing symmetries wastes model capacity
- **Broken symmetries**: External factors may partially break symmetry

Empirical validation catches these issues before architecture commitment.

## Validation Philosophy

### Task symmetry versus model consistency

Define input action T and output representation ρ_out(T). The task relation is target(Tx) = ρ_out(T)target(x), established by independently labeled pairs, a trusted simulator or an explicit domain argument. A model consistency check replaces target by model; it cannot establish the task relation. A constant predictor is a useful negative control for this mistaken inference.

Exact symmetry is a mathematical specification. Finite numeric tests can only support consistency within their tested scope and tolerance. Approximate task relations require justified units, scale, ranges and task-performance evaluation before choosing regularization or augmentation.

### Statistical testing framework

Record the sampling unit, requested and completed counts, transformation distribution, seed and tolerances. Repeated transformations of one sample are correlated; use an appropriate clustered interval or state that uncertainty was not estimated. No universal 100 × 50 count guarantees reliability. A p-value below 0.05 does not establish equivariance without a specified equivalence margin, test and sampling model. Report observed maxima alongside average errors; a mean can hide a violation.

Missing oracle/labels → task NOT_RUN, even if model consistency PASS. Missing model → model NOT_RUN, even if task evidence is supported. Execution problems → ERROR. Measured violations → FAIL, retained if later execution errors. Unsupported ranges and approximate relations are qualifications, not replacements for execution statuses.

## Test Design Principles

### Transformation Sampling

**Continuous groups** (SO(3), SE(3)):
- SO(3): normalized isotropic Gaussian quaternion gives Haar-uniform rotations. SE(3) has no finite uniform probability over all translations; declare a bounded translation distribution.
- Sample the relevant domain and add boundary/identity cases; no finite sample exhausts a continuous group.

**Discrete groups** (Cₙ, Dₙ, Sₙ):
- Test ALL elements if |G| < 1000
- Random sample if |G| is large

### Edge Cases to Test

1. **Identity**: T = e should give zero error
2. **Composition**: T₁ then T₂ vs T₁·T₂
3. **Inverse**: T then T⁻¹ should return to original
4. **Boundary**: Test near data distribution edges

## Interpreting Results

### Error thresholds

Use `abs(actual - expected) <= atol + rtol * abs(expected)` or a stated task-appropriate metric, not universal raw thresholds such as 1e-6. Validate scales against positive/negative controls and relevant dtype. Relative norm error at zero reference norm is undefined/null. Error summaries from no completed tests are null, never zero.

Task evidence, model consistency, group-action checks and distribution checks remain separately identified in the report. Group-axiom samples test an implementation; they do not prove a proposed mathematical structure is a group.

### When Tests Fail

1. **Check data preprocessing**: Centering, normalization may break symmetry
2. **Check boundary conditions**: Padding, cropping effects
3. **Check distributional assumptions**: Symmetry may only hold for certain data subsets
4. **Consider partial symmetry**: May hold only for specific transformations
