# Equivariance Debugging Guide

Step-by-step guide for diagnosing and fixing equivariance bugs.

## Debugging Workflow

```
1. Confirm the bug exists
   └─> Run end-to-end equivariance test

2. Localize the problem
   └─> Run layer-by-layer tests

3. Identify the root cause
   └─> Check common failure patterns

4. Apply the fix
   └─> Implement correction

5. Verify the fix
   └─> Re-run tests
```

## Step 1: Confirm the Bug

### Symptoms of Broken Equivariance

- **Training instability**: Loss oscillates or doesn't converge
- **Inconsistent predictions**: Same input rotated gives different results
- **Test failure**: Equivariance error > threshold
- **Generalization gap**: Model fails on transformed test data

### Quick diagnostic test

Run `audit_equivariance` from [test-templates.md](test-templates.md), providing the same
sampled group element to the input and output actions. Use `audit_invariance` only when
outputs should remain unchanged. Comparing `f(Tx)` directly to `f(x)` incorrectly fails a
valid vector-equivariant model.

## Step 2: Localize the problem

Use explicit layer cases with the layer's local input activations, local input action and
local output action. Capture activations in evaluation mode with forward hooks when needed;
remove hooks in a `finally` block. Distinguish repeated invocations of shared modules and
adapt structured outputs explicitly. Missing/invalid fixtures must not count as passes.

For prefix comparisons, transform each original intermediate with its own representation
action before comparing it to the corresponding transformed-run intermediate. Prefix
failures may propagate from upstream; isolate the local layer before blaming it.
Do not assume failures are monotonic with depth or binary-search arbitrary networks:
a later invariant projection can erase an upstream discrepancy. Sequential prefix wrappers
also omit skip connections and control flow unless deliberately implemented.

## Step 3: Common Failure Patterns

### Pattern 1: Non-Equivariant Nonlinearity

**Symptom**: Error increases after ReLU/activation layers

**Example of broken code**:
```python
# WRONG: ReLU on vector features breaks equivariance
h = F.relu(vector_features)  # vectors are l=1 irreps
```

**Fix**:
```python
# Option 1: Norm-based activation
norm = torch.norm(vector_features, dim=-1, keepdim=True)
h = F.relu(norm) * vector_features / (norm + 1e-8)

# Option 2: Gated activation
gate = torch.sigmoid(scalar_features)
h = gate.unsqueeze(-1) * vector_features

# Option 3: Only activate scalars
scalars = F.relu(scalar_features)  # l=0 irreps
vectors = vector_features  # l=1 irreps unchanged
```

### Pattern 2: Batch Normalization

**Symptom**: Error varies with batch composition or rotation angle

**Why it breaks**: BN computes statistics that aren't equivariant

**Fix options**:
Use statistics and affine terms compatible with the actual representation. Generic
LayerNorm, InstanceNorm or GroupNorm across vector coordinates need not commute with
rotations. For orthonormal e3nn irreps, its norm-based `e3nn.nn.BatchNorm(irreps)` is one
representation-aware choice; validate the configured module on its real features.

### Pattern 3: Padding Issues

**Symptom**: Higher error near image/volume boundaries

**Why it breaks**: Zero padding isn't equivariant to rotations

**Fix**:
```python
# Option 1: Circular padding (for periodic data)
h = F.pad(h, padding, mode='circular')

# Other boundary conditions require a domain/group-specific argument and tests.
# Replicate padding is not a general rotation-equivariance repair.

# Option 3: Larger valid region
# Crop outputs to avoid boundary effects
```

### Pattern 4: Incorrect Representation Matching

**Symptom**: Error at layer boundaries, especially after tensor products

**Example of broken code**:
```python
# WRONG: Mismatched irreps between layers
tp = o3.FullyConnectedTensorProduct(
    "1x0e + 1x1o",
    "1x1o",
    "1x0e + 1x1o"  # Should this be 1x1e?
)
```

**Fix**: Verify irrep parity matches expected output:
```python
# Check what tensor product actually produces
print(tp.irreps_out)  # Verify this matches expectations

# Ensure downstream layers expect the correct irreps
```

### Pattern 5: Numerical Precision

**Symptom**: Small but consistent error everywhere

**Diagnosis**:
```python
# Test in float64
model = model.double()
x = x.double()
# If error drops significantly, it's precision
```

**Fix**:
```python
# Option 1: Use float64 where precision matters
model = model.double()

# Option 2: More numerically stable operations
# Replace: torch.sqrt(x)
# With: torch.sqrt(x + eps)

# Option 3: Orthogonalize rotation matrices periodically
R = orthogonalize(R)  # Gram-Schmidt or SVD
```

### Pattern 6: Custom Layer Bug

**Symptom**: Error isolated to one specific layer

**Debugging checklist**:
```
□ Weight sharing correct?
□ Tensor contraction indices correct?
□ Correct handling of batch dimension?
□ Proper initialization?
□ All operations differentiable?
```

**Debug technique**:
Run the template's local-layer test with its actual input fixture and distinct input/output
actions. Inspect shapes, representations and the exact failing group element. Preserve the
fixture so the failure can be reproduced.

## Step 4: Verification After Fix

Run old and corrected models against the **same recorded input/transform fixtures** and
tolerances using the complete test template. Confirm the known failure is detected in the
old model and passes in the new one; keep a separate negative control. Do not divide by
zero to report an improvement factor when the corrected error is zero. Re-run affected
end-to-end, local-layer and applicable gradient checks, retaining all `ERROR` and `NOT_RUN`
results in the report.

## Debugging Checklist

Before reporting the tested scope as passing (list any omissions as NOT_RUN):

```
□ End-to-end test passes
□ Layer-by-layer tests pass
□ Gradient equivariance verified
□ Multiple input samples tested
□ Full transform range tested
□ Both float32 and float64 tested
□ CPU and GPU tested
□ Different batch sizes tested
```

## Quick Reference: Layer Types and Equivariance

| Layer Type | Usually Equivariant? | Common Issues |
|------------|---------------------|---------------|
| Linear | No | Need weight sharing |
| Conv2d | Translation only | Rotation breaks it |
| G-Conv | Yes (for group G) | Implementation bugs |
| ReLU | Representation-dependent | Coordinatewise ReLU commutes with permutations, not general vector rotations |
| BatchNorm | Representation-dependent | Statistics and affine parameters must respect the action |
| LayerNorm | Representation-dependent | Generic coordinate centering/scaling can break rotation equivariance |
| Dropout | Yes | Same mask for transforms |
| MaxPool | No (usually) | Depends on symmetry |
| MeanPool | Aggregation-dependent | Removes a permutation axis; remaining vector features still rotate |
| Attention | Permutation | Position encoding matters |
| TensorProduct | Yes | Check irrep matching |

## When to Ask for Help

If you've tried the above and still can't fix the issue:

1. **Minimal reproduction**: Create smallest failing example
2. **Document what you tried**: List debugging steps taken
3. **Share exact error values**: Include test output
4. **Library versions**: Note e3nn, PyTorch versions
5. **Check library issues**: Search GitHub issues for similar problems
