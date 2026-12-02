# Numpy Demonstration Scripts

Self-contained scripts that produce the actual numbers backing each high-dim phenomenon. Run via Bash; report the output to the learner.

These NumPy snippets print illustrative measurements. Seed or record the generator state for reproducibility, report actual output, and retain the stated distribution assumptions. Pairwise distances use an N×N matrix, avoiding the former N×N×d allocation. The combined demo illustrates four concentration/geometric effects plus random projection; it does not test the manifold hypothesis.

## Contents
- Concentration of measure (Gaussian shell radius)
- Distance concentration (min/max distance ratio)
- Angle concentration (cosine similarity of random vectors)
- Cube-corner dominance (fraction of cube samples inside ball)
- JL random projection (distance preservation)
- Multi-phenomenon combo (all five at d=1000)

---

## Concentration of measure

```python
import numpy as np
print("d  | mean radius | std radius | √d")
for d in [2, 3, 10, 100, 1000, 10000]:
    samples = np.random.randn(1000, d)
    norms = np.linalg.norm(samples, axis=1)
    print(f"{d:5} | {norms.mean():10.2f} | {norms.std():10.2f} | {np.sqrt(d):.2f}")
```

**What to highlight to the learner:**
- The mean radius approaches √d as d grows; √d is the exact root-mean-square radius, not the exact finite-d mean.
- The std approaches 1/√2≈0.71 at large d, so the *relative* shell width (std/mean) shrinks like 1/√d.

---

## Distance concentration

```python
import numpy as np
print("d  | min dist | max dist | min/max ratio")
N = 1000
for d in [3, 10, 100, 1000, 10000]:
    pts = np.random.randn(N, d)
    dists = np.linalg.norm(pts - pts[0], axis=1)
    dists = dists[1:]  # exclude self
    print(f"{d:5} | {dists.min():8.2f} | {dists.max():8.2f} | {dists.min()/dists.max():.3f}")
```

**What to highlight:**
- The ratio of nearest to farthest grows toward 1.
- In this isotropic-noise example, relative distance contrast is small at large d; measure the actual ratio and task performance.

---

## Angle concentration

```python
import numpy as np
print("d  | cos mean | cos std | 1/√d")
for d in [2, 3, 10, 100, 1000, 10000]:
    v = np.random.randn(1000, d)
    w = np.random.randn(1000, d)
    cos = (v * w).sum(axis=1) / (np.linalg.norm(v, axis=1) * np.linalg.norm(w, axis=1))
    print(f"{d:5} | {cos.mean():+8.4f} | {cos.std():8.4f} | {1/np.sqrt(d):.4f}")
```

**What to highlight:**
- The std of cosine matches 1/√d to high precision.
- In d = 10000, random cosines are essentially in [−0.03, +0.03] — tail events and multiple comparisons still occur; learned anisotropic embeddings need their own baseline.

---

## Cube-corner dominance

```python
import numpy as np
print("d  | fraction of unit-cube samples inside unit ball")
for d in [2, 3, 5, 10, 20, 50, 100]:
    samples = np.random.uniform(-1, 1, size=(10000, d))
    in_ball = (np.linalg.norm(samples, axis=1) < 1).mean()
    print(f"{d:5} | {in_ball:.5f}")
```

**What to highlight:**
- The fraction collapses fast: 78% in 2D, 52% in 3D, 0.25% in 10D, ~0% past d = 30.
- Most of [-1,1]^d is outside the inscribed ball; this does not establish proximity to vertices.

---

## Johnson–Lindenstrauss random projection

```python
import numpy as np
def pair_distances(a):
    squared = np.sum(a * a, axis=1)
    return np.sqrt(np.maximum(squared[:, None] + squared[None, :] - 2 * (a @ a.T), 0))
N, d_orig = 200, 2000
print(f"Projecting {N} points from d={d_orig} to various k:")
print("k   | mean ratio | std ratio")
X = np.random.randn(N, d_orig) / np.sqrt(d_orig)
D_orig = pair_distances(X)
mask = np.triu(np.ones(D_orig.shape, dtype=bool), 1) & (D_orig > 0)
for k in [10, 50, 100, 200, 500]:
    P = np.random.randn(d_orig, k) / np.sqrt(k)
    Y = X @ P
    D_proj = pair_distances(Y)
    ratio = (D_proj[mask] / D_orig[mask])
    print(f"{k:5} | {ratio.mean():9.3f} | {ratio.std():.3f}, max absolute distortion = {np.max(np.abs(ratio - 1)):.3f}")
```

**What to highlight:**
- Compare observed mean, spread and maximum distortion; small average distortion does not guarantee every pair within a tolerance.
- The target dimension bound depends on point count, distortion and failure probability; the original dimension does not appear in its asymptotic form.

---

## Multi-phenomenon combo (all in one)

```python
import numpy as np
def pair_distances(a):
    squared = np.sum(a * a, axis=1)
    return np.sqrt(np.maximum(squared[:, None] + squared[None, :] - 2 * (a @ a.T), 0))
d = 1000
print(f"Demonstrating all five phenomena at d = {d}")
print("=" * 60)

# 1. Concentration of measure
samples = np.random.randn(1000, d)
print(f"1. Gaussian shell:   mean radius = {np.linalg.norm(samples, axis=1).mean():.2f}, expected √d = {np.sqrt(d):.2f}")

# 2. Distance concentration
pts = np.random.randn(1000, d)
dists = np.linalg.norm(pts - pts[0], axis=1)[1:]
print(f"2. Distance ratio:   min/max = {dists.min()/dists.max():.3f} (was 0.12 at d=3)")

# 3. Angle concentration
v = np.random.randn(1000, d); w = np.random.randn(1000, d)
cos = (v * w).sum(axis=1) / (np.linalg.norm(v, axis=1) * np.linalg.norm(w, axis=1))
print(f"3. Random cosine:    std = {cos.std():.4f}, expected 1/√d = {1/np.sqrt(d):.4f}")

# 4. Cube-corner dominance
cube = np.random.uniform(-1, 1, size=(10000, d))
in_ball = (np.linalg.norm(cube, axis=1) < 1).mean()
print(f"4. Cube samples in unit ball: {in_ball:.10f} (essentially zero)")

# 5. JL projection preservation
X = np.random.randn(500, d) / np.sqrt(d)
D_orig = pair_distances(X)
P = np.random.randn(d, 100) / np.sqrt(100)
Y = X @ P
D_proj = pair_distances(Y)
mask = np.triu(np.ones(D_orig.shape, dtype=bool), 1) & (D_orig > 0)
print(f"5. JL d=1000→k=100:  distance ratio = {(D_proj[mask]/D_orig[mask]).mean():.3f} ± {(D_proj[mask]/D_orig[mask]).std():.3f}")
```

**Use this when:** You want to demonstrate the breadth of high-dim weirdness in one shot — useful for an "intro to high-dim thinking" session.
