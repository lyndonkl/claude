# Equivariant Architecture Design Methodology

## Design Principles

### The Equivariant Constraint

An equivariant layer satisfies:
```
f(ρ_in(g) · x) = ρ_out(g) · f(x)
```
where ρ_in and ρ_out are representations of group G on input and output spaces.

### Layer Building Blocks

Convolution characterizations apply to linear maps between appropriate group/homogeneous-space feature functions, under their stated assumptions. For finite-dimensional irrep features, use representation-compatible linear maps (intertwiners); arbitrary dense mixing between scalar, vector, and tensor coordinates need not be equivariant.

## Architecture Patterns

### Pattern 1: Lift → Process → Pool

```
Input (on base space X)
  ↓ Lift to group
Features (on G × X)
  ↓ G-convolution layers
Features (on G × X)
  ↓ Pool over G
Output (invariant)
```

Used by: G-CNNs, steerable CNNs

### Pattern 2: Message Passing

```
Nodes with features
  ↓ Aggregate neighbor messages
  ↓ Update node features
  ↓ (repeat)
Global pooling or node outputs
```

Used by: GNNs, equivariant point cloud networks

### Pattern 3: Tensor Product Networks

```
Features as spherical tensors (irreps)
  ↓ Tensor product layers (Clebsch-Gordan)
  ↓ Linear combinations within irreps
  ↓ Gated nonlinearities
Output irreps
```

Used by: e3nn, NequIP, MACE

## Critical Design Decisions

### Nonlinearity Selection

Coordinate-wise ReLU is compatible with even invariant scalars or permutation representations, but not general rotating vector/tensor coordinates. Odd-parity scalars require parity-compatible functions. Options include invariant gates multiplying equivariant blocks, norm-based rescaling, and equivariant tensor products. Computing a norm alone returns an invariant scalar and changes the representation.

### Normalization

Ordinary BatchNorm, LayerNorm, and InstanceNorm are not universal rotation-equivariant replacements for each other. For orthonormal irreps, compute invariant block statistics, tie affine scales within the block, and restrict bias/centering to trivial scalar channels. Use a representation-aware implementation such as [e3nn BatchNorm](https://docs.e3nn.org/en/stable/api/nn/nn_bn.html); check both training and evaluation behavior. For scalar-channel set/graph models, per-node LayerNorm may preserve node-permutation equivariance without implying rotation equivariance of those channels.

### Pooling and output type

Sum/mean over nodes removes node permutations but retains the value representation: summed vectors still rotate. To obtain an O(3)-invariant graph output, project or contract to even scalars (0e), then pool. Norm-based scalar outputs are invariant for orthonormal representations. Attention weights must transform consistently with nodes and be invariant under other target actions; weighted vector sums remain vectors. Group averaging requires a finite/compact group and invariant measure; arbitrary sampling need not give exact invariance.

## Implementation Checklist

Before implementing:
- [ ] Identify input/output representations
- [ ] Choose basis for feature spaces (irreps for Lie groups)
- [ ] Design layer sequence with correct irrep flow
- [ ] Select equivariant nonlinearities
- [ ] Plan normalization strategy
- [ ] Design pooling for final invariance (if needed)
- [ ] Verify theoretical equivariance of design
