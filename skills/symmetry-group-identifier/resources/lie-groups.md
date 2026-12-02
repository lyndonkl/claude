# Lie Groups Reference for Geometric Deep Learning

This reference covers continuous (Lie) groups commonly used in geometric deep learning.

## What is a Lie Group?

A **Lie group** is a group that is also a smooth manifold, where the group operations (multiplication and inversion) are smooth functions.

**Key insight**: Positive-dimensional Lie groups have local real parameters. Disconnected components require additional labels; discrete groups are zero-dimensional cases.

## The Lie Algebra

Every Lie group G has an associated **Lie algebra** g:
- The tangent space at the identity
- Captures infinitesimal group transformations
- Connected to the group via the exponential map: exp: g → G

## Common Lie Groups in ML

### SO(2) - 2D Rotations

**Matrix form**:
```
R(θ) = [cos(θ)  -sin(θ)]
       [sin(θ)   cos(θ)]
```

**Parameters**: 1 (the angle θ)

**Lie algebra so(2)**:
```
[0  -θ]
[θ   0]
```

**Irreducible representations**:
- Complex exponentials e^{inθ} for integer n
- Over the reals: the trivial 1D representation and 2D rotation representations with positive integer frequencies

### SO(3) - 3D Rotations

**Matrix form**: 3×3 rotation matrices (RᵀR = I, det(R) = 1)

**Parameters**: 3 (axis-angle, Euler angles, or quaternion with constraint)

**Common parameterizations**:
- **Euler angles**: (φ, θ, ψ) - suffer from gimbal lock
- **Axis-angle**: (n, θ) where n is unit vector
- **Quaternions**: (w, x, y, z) with w² + x² + y² + z² = 1
- **Rotation matrix**: 9 numbers with 6 constraints

**Lie algebra so(3)**: 3×3 antisymmetric matrices
```
[0   -ω₃   ω₂]
[ω₃   0   -ω₁]
[-ω₂  ω₁   0]
```

**Irreducible representations**:
| l | Dimension | Example under rotations |
|---|-----------|-------------------------|
| 0 | 1 | Scalar |
| 1 | 3 | Vector |
| 2 | 5 | Symmetric traceless rank-2 tensor |
| l | 2l+1 | Higher angular degree |

SO(3) does not specify inversion parity. Each degree can extend to either parity of O(3); the spherical-harmonic family uses parity (−1)^l.

**Spherical harmonics** Y_l^m form a basis for irrep l.

### O(3) - 3D Rotations + Reflections

**Structure**: O(3) = SO(3) ∪ (inversion × SO(3))

**Two components**:
- det = +1: Proper rotations (SO(3))
- det = -1: Improper rotations (rotoreflections)

**Irreps**: Same dimensions as SO(3), but with parity label:
- **Even (e)**: Unchanged under inversion (ordinary scalars and axial vectors/pseudovectors are examples)
- **Odd (o)**: Change sign under inversion (polar vectors and pseudoscalars are examples)

**e3nn notation**: "1x0e + 1x1o" means 1 even scalar + 1 odd vector

### SE(3) - 3D Rigid Motions

**Elements**: (t, R) where t ∈ ℝ³, R ∈ SO(3), acting by x ↦ Rx + t

**Composition**: (t₁, R₁) · (t₂, R₂) = (t₁ + R₁t₂, R₁R₂)

**Structure**: Semidirect product SE(3) = ℝ³ ⋊ SO(3)

**Parameters**: 6 (3 for rotation + 3 for translation)

**Lie algebra se(3)**: 4×4 matrices
```
[ω̂   v]    where ω̂ is 3×3 antisymmetric
[0   0]
```

**Key property**: Non-compact (translations are unbounded)

### E(3) - Full Euclidean Group

**Elements**: SE(3) + reflections

**Structure**: E(3) = ℝ³ ⋊ O(3)

**Components**: 2 (orientation-preserving and reversing)

**Most common in chemistry**: Isolated molecular energy under parity-symmetric interactions is a common example; external fields and chiral targets require a separate task analysis.

## Representations in Practice

### Spherical Harmonics Basis

For SO(3)/O(3), spherical harmonics provide a basis:

```
Y_l^m(θ, φ) for m ∈ {-l, ..., l}
```

**Properties**:
- Orthonormal on the sphere
- Transform as irrep l under rotations
- Real spherical harmonics often used in ML

### e3nn Irreps Notation

In e3nn, representations are specified as strings:

```
"2x0e + 3x1o + 1x2e"
```

Meaning:
- 2 even scalars (l=0, even parity)
- 3 odd vectors (l=1, odd parity)
- 1 even symmetric traceless rank-2 tensor (l=2, even parity)

Total dimension: 2×1 + 3×3 + 1×5 = 16

### Clebsch-Gordan Coefficients

When combining two irreps, the result decomposes into a sum of irreps:

```
l₁ ⊗ l₂ = |l₁-l₂| ⊕ |l₁-l₂|+1 ⊕ ... ⊕ l₁+l₂
```

**Example**: 1 ⊗ 1 = 0 ⊕ 1 ⊕ 2

Clebsch-Gordan coefficients tell you how to do this combination.
**In e3nn**: `o3.FullyConnectedTensorProduct` handles this automatically.

## Choosing the Right Group

The output action, not whether position or orientation “matters,” determines the requirement. A robot pose may change equivariantly rather than remain fixed.

| Setting | Candidate and condition |
|---------|-------------------------|
| Isolated molecular energy | E(3) invariance under parity-symmetric interactions |
| Chiral label | SE(3) invariance, reflections may change the label |
| Point cloud | SO(3), SE(3), O(3) or E(3), according to supported translation/reflection actions |
| Robotics with fixed gravity | Often a subgroup preserving gravity; full SE(3) only if relevant context transforms jointly |
| Physics simulation | Specify transformed states, fields and boundaries before selecting a group |

## Implementation Tips

### Sampling Random Rotations

**SO(3)**: Use quaternion sampling
```python
# Sample uniform random quaternion
q = np.random.randn(4)
q = q / np.linalg.norm(q)
# Convert to rotation matrix
```

**SO(2)**: Uniform angle
```python
theta = np.random.uniform(0, 2*np.pi)
```

### Numerical Stability

- **Quaternions** are more stable than Euler angles
- **Rotation matrices** have orthogonality constraints to enforce
- **Exponential map** can have numerical issues near identity

### Efficiency Considerations

| Group | Parameter Count | Computational Cost |
|-------|----------------|-------------------|
| SO(2) | 1 | Low |
| SO(3) | 3 | Medium |
| SE(3) | 6 | Medium-High |
| E(3) | 6 + parity | Medium-High |

Higher l irreps are more expensive (dimension 2l+1).
