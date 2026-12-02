# Ablation Tables

For each major construct: what would break if you removed each piece. Algebraic changes follow from the stated replacement; training/generalization effects require evidence and are not universal guarantees. The single most pedagogically valuable step in decoding — these are the answers that build *durable* understanding.

## Contents
- Self-attention
- LayerNorm
- Softmax
- Cross-entropy
- Convolution
- ResNet block
- Dropout
- Diffusion
- Adam optimizer
- Contrastive loss
- VAE

---

## Self-attention

| Remove | What happens | What insight it reveals |
|---|---|---|
| Softmax | Output uses unnormalized, potentially signed score weights; unequal cross-token mixing remains | Softmax supplies nonnegative weights summing to one; it is not the only possible attention normalization |
| √d scaling | At high d, dot products grow large in magnitude, softmax saturates, gradients vanish | √d controls the variance of scores so softmax stays in its useful (non-saturated) regime |
| Separate Q vs K | Scores become a symmetric Gram matrix before masks/row softmax; cross-token attention remains | Separate Q/K allow asymmetric raw scores; row-normalized weights need not be symmetric even when scores are |
| V (use K instead) | Model can only retrieve what tokens advertise about themselves; no separate "content" channel | V is the actual payload — separate from the matching key, allowing rich content unrelated to the matching criterion |
| Multi-head (use single big head) | Single semantic relation per layer; loses ability to attend along multiple axes simultaneously | Heads parallelize attention over multiple subspaces, allowing simultaneous specialization |
| Linear projections (Q = K = V = X) | Output is softmax(XXᵀ/√d)X: input-dependent mixing without learned Q/K/V projections; softmax need not preserve the rank of XXᵀ | The projections are what *learn* what to ask, advertise, and deliver |

---

## LayerNorm

| Remove | What happens | What insight it reveals |
|---|---|---|
| Centering (mean subtraction) | Activations drift; downstream layers see shifting input distributions | Centering is the cheap fix for input-mean drift across training |
| Rescaling (std division) | Activations explode or vanish at different rates per layer | Rescaling tames the magnitude so deep stacks remain trainable |
| Learnable γ | Outputs are forced to unit variance — sometimes the next layer wants more variance | γ recovers the expressive freedom that strict normalization removed |
| Learnable β | Outputs are forced to zero mean — sometimes the next layer wants a non-zero mean | β recovers the expressive freedom that centering removed |
| Whole LayerNorm | Deep networks become much harder to train; small changes in early layers compound badly | LayerNorm's job is to *cap* the badness of activation drift, decoupling layers' optimization |

---

## Softmax

| Remove | What happens | What insight it reveals |
|---|---|---|
| Exp (use raw scores + normalize) | Negative scores produce negative "probabilities"; positivity broken | Exp ensures positivity in a smooth, monotone way |
| Normalize | Outputs no longer sum to 1; downstream cross-entropy breaks | Normalize is what makes softmax a *distribution*, not just a positivity wrapper |
| Use elementwise sigmoid instead | Loses sharpness scaling — sigmoid doesn't amplify contrast the way exp does | Exp's amplification is what makes softmax sharper at high contrast and smoother at low contrast |

---

## Cross-entropy

| Remove | What happens | What insight it reveals |
|---|---|---|
| Log | With the log replaced by identity, loss is −Σ pᵢqᵢ, not squared error; the penalty for near-zero truth probability is bounded | The log is what blows up when q assigns near-zero probability to a true outcome |
| Weighting by p (use uniform) | Loss measures total log-prob across all classes equally, ignoring which class is actually true | Weighting by p focuses the loss on the *truth* — this is what makes it correct for one-hot classification |
| Negative sign | Loss prefers low log-prob — opposite of what you want | The negative sign converts "log-prob you want to maximize" into "loss you want to minimize" |

---

## Convolution

| Remove | What happens | What insight it reveals |
|---|---|---|
| Weight sharing (use unique weights per position) | Becomes locally-connected layer; loses translation equivariance, parameter count explodes | Weight sharing *is* the translation equivariance prior; it's the most important inductive bias of conv |
| Locality (full receptive field per position) | Becomes a fully-connected layer; loses spatial structure exploitation, parameter count explodes more | Locality is the prior that "nearby pixels matter most" |
| Stride / pooling | Output is the same spatial size as input; lose multi-scale feature extraction | Downsampling is what builds the hierarchy of receptive field sizes |
| Multiple channels (use 1) | Each layer can only learn one feature map | Multiple output channels = multiple parallel feature detectors at the same scale |

---

## ResNet block

| Remove | What happens | What insight it reveals |
|---|---|---|
| Identity skip | Very deep networks become nearly untrainable; gradients vanish through stacks of nonlinearities | The skip is the gradient highway — without it, depth becomes destructive |
| Learnable f (just identity) | Every layer is a no-op; whole network can't learn anything | f is where the actual learning happens; the skip is *only* an aid, not a replacement |
| Sum (use concat instead) | Channel count grows with depth; computationally expensive; loses the "small correction" interpretation | The sum makes f a *delta* added to x, so f can be small and still useful |

---

## Dropout

| Remove | What happens | What insight it reveals |
|---|---|---|
| The mask | This dropout regularizer is removed; other regularizers may remain and overfitting is an empirical risk | The random mask forces redundancy across neurons |
| Rescaling (1/keep_prob) | Train and inference activation scales mismatch; predictions are systematically wrong at inference | The rescale keeps expected activation the same with or without dropout, making the train/test gap clean |

---

## Diffusion (one step)

| Remove | What happens | What insight it reveals |
|---|---|---|
| Noise schedule (use single noise level) | Denoising target is too hard; one step from pure noise to clean image is asking for too much | The schedule decomposes a hard generation task into many easy denoising tasks |
| Time conditioning of denoiser | Denoiser must be the same function at all noise levels — forced to compromise | Conditioning on t lets the denoiser specialize: subtle refinements at low t, coarse structure at high t |
| Multiple sampling steps (use one) | An unadapted multistep sampler may degrade; trained one-step or distilled models require their own analysis | Many small denoising steps allow the model to gradually shape noise into structure |
| Stochastic sampling (use deterministic) | A deterministic sampler can still generate diverse samples from different initial noise; diversity/quality changes depend on model and schedule | The sampling stochasticity is a *trade-off knob* between diversity and quality |

---

## Adam optimizer

| Remove | What happens | What insight it reveals |
|---|---|---|
| First moment (m, momentum) | Updates become more noisy; convergence is slower in flat regions | Momentum smooths noisy gradients, accelerating in consistent directions |
| Second moment (v, per-coord scaling) | All parameters get the same effective learning rate — embeddings update at the same rate as LayerNorm γ, badly | Per-coord rescaling is what gives Adam its "no manual tuning per parameter" reputation |
| Bias correction (m̂, v̂) | Both moments are biased toward zero, but their ratio is not necessarily too small: with β₁=.9, β₂=.999 and negligible ε, the first uncorrected step is about3.16× the corrected step | Bias correction removes the initialization factors from the moments; warmup is a separate optimization choice |
| ε in denominator | Division by zero when v = 0 (parameter never moved) | ε is just a numerical safety; tiny conceptually |

---

## Contrastive loss (InfoNCE)

| Remove | What happens | What insight it reveals |
|---|---|---|
| Negatives (maximize positive similarity, or minimize its negative) | For normalized/cosine similarity, a shared unit vector maximizes every positive pair; with unbounded dot products, norms can instead grow without a finite maximum | Negatives are what *prevent* collapse — they force z to remain distinguishable |
| Softmax / cross-entropy structure (use raw similarity) | No relative scaling; magnitude of similarity dominates and signal-to-noise is poor | Softmax converts absolute similarities into relative weights, which is what cross-entropy needs |
| Temperature τ (use 1) | Loss may be too smooth (large τ) or too sharp (small τ) for the task | τ tunes how aggressively close negatives are pushed away — a critical hyperparameter |

---

## VAE

| Remove | What happens | What insight it reveals |
|---|---|---|
| KL regularizer | Latent space collapses into disjoint clusters around each training x; sampling produces noise | The KL is what forces latent overlap, which is what makes the space *generative* (samplable) |
| Reconstruction term | Encoder is free to ignore x entirely; latent posterior matches the prior trivially (posterior collapse) | The reconstruction term is what forces the latent to actually carry information about x |
| Reparameterization trick | Sampling z is non-differentiable; can't backprop through the encoder | Reparam is the trick that makes the entire VAE differentiable — without it, you'd need REINFORCE or similar |
| Stochastic z (use deterministic z = μ) | The reconstruction path becomes deterministic; if KL remains, this is not an ordinary unregularized autoencoder. Generation quality depends on the resulting latent distribution | The stochasticity is what forces the latent to be a *distribution* with well-defined smooth structure |

For the attention definition and scaling assumptions, see [Attention Is All You Need](https://arxiv.org/abs/1706.03762). For moment correction, see [Adam](https://arxiv.org/abs/1412.6980).
