# Worked Rebuilds

One full rebuild per high-dim phenomenon. Each follows the workflow: identify the lie → name the phenomenon → show the mechanism → install the correct picture → verify → generalize.

## Contents
- Concentration of measure (Gaussian shells)
- Distance concentration (nearest neighbor breakdown)
- Angle concentration (random vectors are nearly orthogonal)
- Cube-corner dominance (volume distribution in hypercubes)
- Manifold hypothesis (intrinsic vs ambient dimension)
- Bonus: johnson–lindenstrauss (random projections preserve distances)
- Bonus: saddle-point dominance in high-dim loss landscapes

---

## Concentration of measure (Gaussian shells)

> **Learner's confusion:** "I sampled 1000 points from a 1000-dim standard Gaussian and they're all around 31 units from the origin. Shouldn't they be near 0, where density is highest?"

**The 3D intuition that misled them:** "Density peak = where samples cluster." In 2D or 3D, samples from a Gaussian visually pile up around the origin.

**The phenomenon:** Concentration of measure. For a standard Gaussian in d dimensions, almost all samples lie on a thin shell at radius √d. As d grows, the shell becomes proportionally thinner.

**Mechanism:** What you sample is determined by *density × volume*. The density of a standard Gaussian at radius r is proportional to e^(−r²/2). The volume at radius r (a thin spherical shell) is proportional to r^(d−1). The product is r^(d−1)·e^(−r²/2). Take the derivative and set to zero: maximum at r = √(d−1) ≈ √d. In d=3 the radial mode is √2≈1.41; the mean is ≈1.60 and root-mean-square radius is √3≈1.73. In d = 1000, that's √1000 ≈ 31.6 (very far from origin).

The radial volume term changes the peak even in 3D. For N(0,I_d), radial standard deviation approaches 1/√2 while the mean grows like √d; the concentration is relative, not a vanishing absolute width.

**Correct picture:** A high-dim Gaussian is a *thin spherical shell* at radius √d, not a blob centered at the origin. The shell gets thinner (relative to its radius) as d grows.

**Verify (run this):**
```python
import numpy as np
for d in [2, 3, 10, 100, 1000]:
    samples = np.random.randn(1000, d)
    norms = np.linalg.norm(samples, axis=1)
    print(f"d={d:4}: mean radius = {norms.mean():.2f}, std = {norms.std():.2f}, expected √d = {np.sqrt(d):.2f}")
```

Output (representative):
```
d=   2: mean radius = 1.25, std = 0.66, expected √d = 1.41
d=   3: mean radius = 1.60, std = 0.69, expected √d = 1.73
d=  10: mean radius = 3.08, std = 0.71, expected √d = 3.16
d= 100: mean radius = 9.95, std = 0.71, expected √d = 10.00
d=1000: mean radius = 31.61, std = 0.71, expected √d = 31.62
```

The std approaches 1/√2≈0.71 as d grows; finite-dimensional values differ. So the *relative* shell thickness (std / mean) shrinks like 1/√d — the shell gets sharper.

**Generalize:**
- "Most samples are near the mode" → false in high D.
- Straight-line interpolation can leave the typical radial region of an isotropic Gaussian prior; compare spherical interpolation and actual decoder results rather than declaring one universally correct.
- "VAE latents are clustered near zero" → no, they're on a shell at √d.
- Radius can still detect outliers when compared with the correct reference radial distribution; concentration makes deviations meaningful.

---

## Distance concentration (nearest neighbor breakdown)

> **Learner's confusion:** "I'm using k-NN on 2048-D embeddings and the results feel random. Did I do something wrong?"

**The 3D intuition that misled them:** "The nearest neighbor is meaningfully closer than the rest." In 3D, distances are well-spread; the nearest is often 2× closer than the median.

**The phenomenon:** Distance concentration. For isotropic noise with suitable tails and sample-size growth, relative distance contrast can shrink. This is not a theorem for every high-dimensional dataset.

**Mechanism:** Take a query q and N random points in d-D space. For independent standardized coordinates with finite fourth moments, the squared Euclidean distance is a sum with mean and variance order d. Its standard deviation is order √d, so relative fluctuations shrink; the Euclidean distance itself has scale√d, not d. As d grows, all distances bunch around their common mean.

**Correct picture:** In high D, "the nearest neighbor" is barely distinguishable from "any other point". This noise example motivates checking task structure, feature scaling and metric choice. Learned embeddings or dimension reduction may help. For unit vectors, squared Euclidean distance is 2−2cosine, so their rankings coincide; cosine does not escape isotropic concentration.

**Verify (run this):**
```python
import numpy as np
N, q_idx = 1000, 0
for d in [3, 10, 100, 1000, 10000]:
    pts = np.random.randn(N, d)
    dists = np.linalg.norm(pts - pts[q_idx], axis=1)
    dists = dists[1:]  # exclude self
    print(f"d={d:5}: min/max ratio = {dists.min()/dists.max():.3f}, mean = {dists.mean():.2f}")
```

Representative output (random draws vary; report actual results):
```
d=    3: min/max ratio = 0.121, mean = 2.01
d=   10: min/max ratio = 0.337, mean = 4.23
d=  100: min/max ratio = 0.728, mean = 14.05
d= 1000: min/max ratio = 0.901, mean = 44.65
d=10000: min/max ratio = 0.969, mean = 141.40
```

This illustrative isotropic-noise run has little relative distance contrast; structured data can behave differently.

**Generalize:**
- Noise dimensions can reduce distance contrast for k-NN, similarity search and LOF; useful structured data need not exhibit this failure.
- This is *why* embedding learning matters: it introduces structure that breaks the concentration where the structure exists (semantically similar items get close), while the rest of the space stays concentrated (semantically unrelated items stay far).
- Use the embedding model's intended metric and validate it on the task. Norm may carry information; cosine is not inherently superior.

---

## Angle concentration (random vectors are nearly orthogonal)

> **Learner's confusion:** "Why is the cosine similarity between two random 1024-D vectors always near zero?"

**The 3D intuition that misled them:** "Random vectors should have random angles between them, ranging from 0° to 180°." In 2D or 3D, this is roughly true.

**The phenomenon:** Angle concentration. For independent uniform directions on the unit sphere in d dimensions, cosine has mean 0 and standard deviation 1/√d.

**Mechanism:** Cosine similarity = (v · w) / (|v||w|). For two random Gaussian vectors, v · w is a sum of d products of independent N(0,1) variables. By the central limit theorem, this sum has mean 0 and variance d. After dividing by |v||w| ≈ √d × √d = d, the std of cos θ is 1/√d. As d grows, cos θ concentrates ever more tightly around 0 — meaning angles concentrate around 90°.

**Correct picture:** In high D, almost all pairs of random vectors are nearly perpendicular. There's a *huge* amount of "orthogonal room" in high D — way more orthogonal directions than the dimension itself, in the approximate sense.

**Verify (run this):**
```python
import numpy as np
for d in [2, 3, 10, 100, 1000, 10000]:
    v = np.random.randn(1000, d)
    w = np.random.randn(1000, d)
    cos = (v * w).sum(axis=1) / (np.linalg.norm(v, axis=1) * np.linalg.norm(w, axis=1))
    print(f"d={d:5}: cos mean = {cos.mean():+.4f}, cos std = {cos.std():.4f}, 1/√d = {1/np.sqrt(d):.4f}")
```

Representative output (random draws vary; report actual results):
```
d=    2: cos mean = +0.0008, cos std = 0.7081, 1/√d = 0.7071
d=    3: cos mean = +0.0007, cos std = 0.5784, 1/√d = 0.5774
d=   10: cos mean = -0.0028, cos std = 0.3160, 1/√d = 0.3162
d=  100: cos mean = +0.0001, cos std = 0.1003, 1/√d = 0.1000
d= 1000: cos mean = -0.0003, cos std = 0.0316, 1/√d = 0.0316
d=10000: cos mean = +0.0000, cos std = 0.0100, 1/√d = 0.0100
```

The measured standard deviation approximates the population value 1/√d. In 10000D, random cosines fall in roughly [−0.03, +0.03].

**Generalize:**
- For independent uniform directions, the baseline cosine is near 0. Learned anisotropic embeddings need their own baseline, and many comparisons increase false-match risk.
- Learned embeddings can encode semantic structure, but no universal 0.5 threshold or zero unrelated-pair baseline follows from dimension alone.
- Validate thresholds against relevant positives/negatives and search-set size; false matches remain possible.

---

## Cube-corner dominance (volume distribution in hypercubes)

> **Learner's confusion:** "Why doesn't uniform sampling in [-1, 1]^1000 land inside the unit ball?"

**The 3D intuition that misled them:** "A ball fills most of its bounding box." In 3D, the unit ball is 52% of the unit cube — the corners are a small leftover.

**The phenomenon:** Cube-corner dominance. As d → ∞, the ratio Vol(ball) / Vol(cube) → 0. Most volume lies outside the inscribed ball; this does not mean samples lie close to vertices.

**Mechanism:** Vol(unit cube in d-D) = 2^d. Vol(unit ball in d-D) = π^(d/2) / Γ(d/2 + 1). The ratio is π^(d/2) / (Γ(d/2 + 1) · 2^d). For d = 1, ratio = 1 (ball *is* cube). For d = 2, ratio = π/4 ≈ 0.79. For d = 3, ratio ≈ 0.52. For d = 10, ratio ≈ 0.0025. For d = 100, ratio ≈ 10^(-70). The factorial in the denominator crushes the exponential numerator.

**Correct picture:** In high D, the ball is a tiny speck inside the cube. For a uniform point in [-1,1]^d, squared distance from the origin has mean d/3. Distance to the nearest vertex also has squared mean d/3, so typical points are not close to a vertex.

**Verify (run this):**
```python
import numpy as np
for d in [2, 3, 10, 100, 1000]:
    samples = np.random.uniform(-1, 1, size=(10000, d))
    in_ball = (np.linalg.norm(samples, axis=1) < 1).mean()
    print(f"d={d:5}: fraction in unit ball = {in_ball:.5f}")
```

Representative output (random draws vary; report actual results):
```
d=    2: fraction in unit ball = 0.78519
d=    3: fraction in unit ball = 0.52280
d=   10: fraction in unit ball = 0.00254
d=  100: fraction in unit ball = 0.00000
d= 1000: fraction in unit ball = 0.00000
```

Past d = 10, you essentially never sample inside the ball.

**Generalize:**
- "Sampling uniformly in a bounding box" is a terrible way to sample inside a high-dim convex region.
- The notion of "the unit cube has corners that are 'far' from the center" gets more extreme: in d-D, a corner is at distance √d from the center, while the inscribed ball has radius 1.
- A bounding-box sampler is inefficient for rejection-sampling the inscribed ball; do not infer corner proximity or optimization quality from that fact alone.

---

## Manifold hypothesis (intrinsic vs ambient dimension)

> **Learner's confusion:** "Image classifiers work on 224 × 224 × 3 = 150,528-dim inputs. How is that not impossible?"

**The 3D intuition that misled them:** "If a vector has d dimensions, it has d degrees of freedom." For a *random* vector, that's true. For *real-world data*, it's wildly false.

**The phenomenon:** Manifold hypothesis. Some datasets concentrate near lower-dimensional structure. Its dimension depends on the data, scale, noise and estimator; the manifold hypothesis is an approximation to test.

**Mechanism:** Most of the 150,528-dim space corresponds to *noise images* — uniform random pixel values. Natural images form an extremely small subset, parameterized by a much smaller number of latent factors (object identity, pose, lighting, texture, etc.). A lower-dimensional manifold can approximate some image collections at a chosen resolution and noise scale; this is a modeling hypothesis, not an identity for all natural images.

**Correct picture:** A high-dimensional image collection may admit a lower-dimensional approximation; do not assign 50–200 degrees of freedom without an applicable measurement. Lower-dimensional structure is one possible inductive bias, not a necessary condition for all learning.

**Verify (run this on a real dataset):**
```python
# requires scikit-learn and a dataset like MNIST
from sklearn.datasets import fetch_openml
from sklearn.decomposition import PCA
import numpy as np

mnist = fetch_openml('mnist_784', version=1, as_frame=False)
X = mnist.data[:5000] / 255.0  # 5000 images, 784 dims each
pca = PCA().fit(X)
explained = np.cumsum(pca.explained_variance_ratio_)
for k in [1, 5, 10, 20, 50, 100, 200, 500]:
    print(f"first {k:3} components explain {explained[k-1]*100:.1f}% of variance")
```

Output (approximate):
```
first   1 components explain 9.7% of variance
first   5 components explain 32.9% of variance
first  10 components explain 48.7% of variance
first  20 components explain 64.5% of variance
first  50 components explain 82.6% of variance
first 100 components explain 91.4% of variance
first 200 components explain 97.0% of variance
first 500 components explain 99.9% of variance
```

This PCA example measures variance retained by a linear subspace on a particular sample. It neither proves a nonlinear manifold dimension nor guarantees preservation of task-relevant features.

**Generalize:**
- Learnability also depends on targets, structure, sample size and inductive bias; a simple target can be learnable even on full-dimensional data.
- Generative models can represent useful structure, but their latent coordinates need not equal intrinsic manifold coordinates.
- Self-supervised learning, contrastive learning, dimensionality reduction — all are manifold-discovery tools.
- The manifold hypothesis is *empirical*, not proven. Some data really does fill its ambient space (random noise, white noise images). Assess its suitability for the actual dataset instead of assuming it universally.

---

## Bonus: Johnson–Lindenstrauss (random projections preserve distances)

> **Learner's confusion:** "I have 100,000-dim embeddings. I want to compress them to 1,000-dim for cheaper search. Won't that destroy the distances?"

**The 3D intuition that misled them:** "Compression destroys structure. Of course you lose information when you go from 100K to 1K dims."

**The phenomenon:** Johnson–Lindenstrauss lemma. A random linear projection from d to k dimensions preserves all pairwise distances to within a factor of (1 ± ε), as long as k = O(log(N)/ε²), *regardless* of d. The hidden constants and failure probability matter: the conservative bound used by scikit-learn gives 11841 dimensions for N=1 million and ε=.1, not 1400. The original d = 100,000 doesn't enter the bound.

**Mechanism:** A random projection acts on each pairwise difference vector. With Gaussian projection entries N(0,1/k), projected squared length has expectation equal to the original squared length. Distortion concentrates as k grows ; the probability of a fixed relative deviation decreases exponentially in k under the Gaussian construction. The all-pairs bound depends on N (the number of points), distortion and the desired failure probability, not the original d.

**Correct picture:** A fixed finite point set can admit a lower-dimensional distance-preserving embedding with high probability under the specified bound; this does not prove a low-dimensional data manifold. You can shed most of the dimensions with a *random* projection (no learning required) and keep all distances nearly intact. The price is logarithmic in the number of points.

**Verify (run this):**
```python
import numpy as np
def pair_distances(a):
    squared = np.sum(a * a, axis=1)
    return np.sqrt(np.maximum(squared[:, None] + squared[None, :] - 2 * (a @ a.T), 0))
N, d, k = 200, 2000, 200
X = np.random.randn(N, d) / np.sqrt(d)
P = np.random.randn(d, k) / np.sqrt(k)
Y = X @ P
# pairwise distances in original
D_orig = pair_distances(X)
D_proj = pair_distances(Y)
mask = np.triu(np.ones(D_orig.shape, dtype=bool), 1) & (D_orig > 0)
ratio = D_proj[mask] / D_orig[mask]
print(f"projection distance / original: mean = {ratio.mean():.3f}, std = {ratio.std():.3f}, max absolute distortion = {np.max(np.abs(ratio - 1)):.3f}")
```

Illustrative output: ratio mean near 1 and standard deviation around.05. Report the actual maximum distortion as well; a mean/std does not certify every pair within a chosen tolerance.

**Generalize:**
- JL concerns a finite set and a specified distortion/probability bound, not a guarantee for every future point or a learned manifold.
- Random projection trades dimensions against distortion and failure probability; validate the actual retrieval task.
- Some nearest-neighbor methods use random projections; ANN algorithms do not all implement the JL construction.

---

## Bonus: Saddle-point dominance in high-dim loss landscapes

> **Learner's confusion:** "Gradient descent should get stuck in local minima everywhere. Why does it ever converge?"

**The 3D intuition that misled them:** Loss landscapes are like 3D bowls; you slide down and possibly get stuck in a side-bowl that's a local minimum.

**The phenomenon:** Nonconvex objectives can have saddle points, flat regions and local minima. Their proportions depend on the objective or random-landscape model, not dimension alone.

**Mechanism:** At a twice-differentiable critical point, a positive-definite Hessian is sufficient for a strict local minimum, an indefinite Hessian indicates a saddle, and a singular positive-semidefinite Hessian needs higher-order analysis. Eigenvalue signs are generally dependent; a 2^(−d) heuristic is not a theorem about neural networks. The simple objective f(x)=||x||² has one minimum in every dimension.

**Correct picture:** Inspect curvature and the actual training dynamics. Noise can help escape some saddles, but neither automatic escape nor equal-quality minima is guaranteed.

**Generalize:** Compare a quadratic minimum and an indefinite quadratic saddle numerically. Distinguish observations from assumptions about a model family; do not infer optimizer superiority from dimensionality alone.

For projection scaling and conservative bounds, see [scikit-learn random projection](https://scikit-learn.org/stable/modules/random_projection.html).
