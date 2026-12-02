---
name: symmetry-validation-suite
description: Provides empirical test protocols and metrics to validate whether hypothesized symmetries actually hold in data or models before committing to equivariant architecture. Includes invariance/equivariance testing, group structure verification, and distribution analysis under transforms. Use when testing invariance, validating equivariance, checking symmetry assumptions, debugging symmetry-related model failures, or needing data-driven validation before architecture decisions.
---

# Symmetry Validation Suite

Wrong symmetry assumptions hurt model performance -- too much symmetry over-constrains, while missing symmetry wastes capacity. Validate before committing to equivariant architecture.

## Workflow

Copy this checklist and track your progress:

```
Symmetry Validation Progress:
- [ ] Step 1: List symmetry hypotheses to test
- [ ] Step 2: Design transformation test sets
- [ ] Step 3: Run invariance/equivariance tests
- [ ] Step 4: Verify group structure
- [ ] Step 5: Analyze data distribution under transforms
- [ ] Step 6: Document validation results
```

**Step 1: List symmetry hypotheses to test**

Gather candidate symmetries from previous discovery work. For each, document the valid input domain, target meaning/units, input and output actions driven by the same group element, and the task evidence available (trusted simulator, domain argument or independently labeled transformed pairs). Separately list any runnable model/checkpoint to audit. Missing task evidence is NOT_RUN for task validation; a constant model can pass invariance while the task violates it. Prioritize testing low-confidence hypotheses. If no hypotheses exist, work with user through domain analysis to identify candidate symmetries first.

**Step 2: Design transformation test sets**

For each symmetry, create test protocol: Sample representative inputs from data distribution. Define transformation sampling strategy (random rotations, all permutations, etc.). Choose sample sizes for the intended domain and error tolerance; no fixed count guarantees statistical significance. Record seeds, versions, dtype/device and held-out sampling units. Consider edge cases and boundary conditions. See [Transformation Sampling](#transformation-sampling) for guidance. For detailed methodology, consult [Methodology Details](./resources/methodology.md).

**Step 3: Run invariance/equivariance tests**

Run **task consistency** against independent transformed targets or a trusted oracle, and **model consistency** against the provided model as separate tracks. For invariance compare f(Tx) with f(x); for equivariance compare f(Tx) with ρ_out(T)f(x), using the identical T on both sides. A model result cannot fill a missing task result. Use the [Testing Protocols](#testing-protocols) and [runnable adapters](./resources/test-examples.md). Preserve every planned test as PASS, FAIL, ERROR or NOT_RUN; failures or missing checks cannot disappear in averages.

**Step 4: Verify group structure**

Check that claimed transformations form a valid group: Test closure (composition of two transforms is a transform). Test associativity. Verify identity element exists. Verify inverses exist. For Lie groups, check that generators close under commutator. See [Group Structure Tests](#group-structure-tests).

**Step 5: Analyze data distribution under transforms**

Check if transformed data stays in-distribution: Apply transforms to training data. Compare statistics of original vs transformed data. Check for distributional shift that might break assumptions. Identify transformation ranges that maintain validity. Distribution agreement is a separate diagnostic, not proof of the target relation. A valid task symmetry may transform examples outside the observed training distribution. Record unsupported ranges and boundary effects.

**Step 6: Document validation results**

Create validation report using [Output Template](#output-template). For each symmetry: state hypothesis, test methodology, quantitative results, separate task and model statuses with observed errors and missing evidence. Recommend whether to use hard equivariance constraint, soft constraint (regularization), data augmentation, or no symmetry at all. Quality criteria for this output are defined in [Quality Rubric](./resources/evaluators/rubric_validation.json).

## Testing Protocols

### Shared action and execution contract

Use the canonical [model-auditor helpers](../model-equivariance-auditor/resources/test-templates.md) for real floating-point tensor models; save their runnable block as `equivariance_audit.py` in the consumer project before importing the adapters. They define absolute/relative errors, same-shaped finite outputs, dtype/device handling, restored eval mode and explicit result statuses. Supply representation-aware wrappers for other outputs.

For independently labeled pairs, compare the observed target at T(x) with the specified output action on the original label. For a trusted executable oracle, run the same paired-action protocol on the oracle and label the result **task evidence**, recording its provenance and limitations. Categorical labels need an exact label comparison or a justified task metric, not an arbitrary tensor cast. If no oracle/pairs are available, report task evidence as NOT_RUN and give a conditional design only.

Protocol (pseudocode, not a standalone Python implementation):

```text
For each planned sample and group element T:
  Obtain original and transformed inputs within the stated domain.
  Compare independent target(Tx) with output_action(target(x), T), if available.
  Separately compare model(Tx) with output_action(model(x), T), if runnable.
  Record outcome, observed error, sample ID and T; retain execution errors.
Report counts requested/completed and all omitted tracks.
```

### Statistical interpretation

- Predeclare tolerances using units, scale, dtype, numerical controls and task requirements. Use absolute plus relative tolerances near zero; undefined relative error is null.
- Report coverage, counts, worst-case observed error and summary statistics. Transformations of the same example are dependent; account for that dependence in intervals.
- A finite passing sample is evidence for that scope, not proof of an exact symmetry. Do not interpret a generic p < 0.05 as proof of equivariance; an equivalence test requires a specified margin, sampling model and test.
- Use passing and deliberately violating controls. Preserve FAIL if a later execution errors, and keep incomplete counts/error details visible.

## Transformation Sampling

### Continuous Groups

| Group | Sampling Strategy |
|-------|-------------------|
| SO(2) | Uniform random angles θ ∈ [0, 2π) |
| SO(3) | Normalize an isotropic Gaussian quaternion for Haar-uniform rotations; uniform axis/angle separately is not Haar-uniform |
| SE(3) | Haar-uniform rotation plus a declared bounded translation distribution; no uniform probability over all translations |
| Translations | Uniform within expected data range |

### Discrete Groups

| Group | Sampling Strategy |
|-------|-------------------|
| Cₙ | All n rotations |
| Dₙ | All 2n elements (rotations + reflections) |
| Sₙ | Random permutations (full enumeration if n ≤ 6) |

## Group Structure Tests

### Closure Test

```
For random g₁, g₂ ∈ G:
  Compute g₃ = g₁ · g₂
  Verify g₃ ∈ G (within numerical tolerance)
```

### Associativity Test

```
For random g₁, g₂, g₃ ∈ G:
  Compute (g₁ · g₂) · g₃
  Compute g₁ · (g₂ · g₃)
  Verify equality (within tolerance)
```

### Identity and Inverse Test

```
For random g ∈ G:
  Verify g · e = e · g = g
  Find g⁻¹ and verify g · g⁻¹ = e
```

## Interpretation Guide

### Evidence and decisions

| Observed result | Interpretation and next step |
|-----------------|------------------------------|
| Task relation supported; model PASS | Consider hard equivariance only within justified task assumptions; sampled tests are not universal proof |
| Task relation supported; model FAIL | Debug implementation, preprocessing and actions |
| Task relation violated | Do not impose that exact task symmetry; consider a justified restricted domain |
| Approximate task relation within a declared tolerance | Compare soft constraints or augmentation on held-out task performance |
| Task NOT_RUN; model PASS | Model is consistent on tested pairs; task assumption remains unverified |
| ERROR or missing required check | Needs attention; no successful validation claim |

## Output Template

```
SYMMETRY VALIDATION REPORT
==========================

Tested Symmetries:

1. [Transformation]: [Invariance/Equivariance]
   - Track: [Task evidence / Model consistency / Group action / Distribution]
   - Evidence and actions: [Provenance, input action, output action, shared parameter]
   - Sample size: [N samples × M transforms]
   - Mean error: [value]
   - Max error: [value]
   - Pass rate: [%] at threshold [value]
   - RESULT: [PASS/FAIL/ERROR/NOT_RUN]
   - Recommendation: [Hard constraint/Soft/Augmentation/None]

2. [Transformation]: [Invariance/Equivariance]
   ...

Group Structure:
- Closure: [PASS/FAIL/ERROR/NOT_RUN]
- Associativity: [PASS/FAIL/ERROR/NOT_RUN]
- Identity/Inverse: [PASS/FAIL/ERROR/NOT_RUN]

Distribution Analysis:
- Transform range where symmetry holds: [bounds]
- Detected breaking factors: [list]

SUMMARY:
- Supported task relations: [list, tested scope and assumptions]
- Unknown/unassessed: [missing evidence, failed execution or omitted tracks]
- Rejected symmetries: [list]
- Architecture recommendation: [Conditional if evidence missing; group specification and limitations]
```
