# Equivariant Architecture Code Templates

Implementation skeletons for common equivariant architectures. Each requires its named library and domain-specific data preparation; verify the configured representation, graph/grid action, dtype, and boundary conditions numerically before use.

## Contents
- [E(3) graph network](#template-1-e3-equivariant-gnn-e3nn)
- [Discrete group CNN](#template-2-discrete-group-cnn-escnn)
- [Permutation-invariant set network](#template-3-permutation-invariant-set-network)
- [Permutation-equivariant graph network](#template-4-graph-neural-network-permutation-equivariant)
- [Usage notes](#usage-notes)

## Template 1: E(3) Equivariant GNN (e3nn)

For molecular property prediction with E(3) symmetry.

Inputs: floating node features in `irreps_in`, finite positions `[N,3]`, integer directed edges `[2,E]`, and contiguous graph IDs `[N]`. Graphs must be nonempty; edges must connect nodes within the same graph, exclude coincident endpoints, and be constructed from symmetry-preserving criteria (e.g., distance). Node features transform by their declared irreps; absolute coordinates belong in `pos`, not scalar feature channels. Apply the same node permutation to features, positions, edges, and graph IDs.

The default 0e head is invariant under O(3), translations, and node permutations. A nontrivial `irreps_out` instead gives a graph-level equivariant output. This is a minimal skeleton, not a calibrated molecular potential or a claim about prediction quality. It requires PyTorch and e3nn; aggregation uses PyTorch directly.

```python
import torch
import torch.nn as nn
from e3nn import o3
from e3nn.nn import FullyConnectedNet


class E3EquivariantGNN(nn.Module):
    """Relative-position GNN; E(3) = R^3 semidirect O(3)."""

    def __init__(self, irreps_in="1x0e",
                 irreps_hidden="32x0e + 8x1o + 4x2e",
                 irreps_out="1x0e", num_layers=3,
                 max_radius=5.0, num_basis=8):
        super().__init__()
        if num_layers < 1 or max_radius <= 0 or num_basis < 1:
            raise ValueError("Require positive layers, radius, and basis count")
        self.irreps_in = o3.Irreps(irreps_in)
        self.irreps_hidden = o3.Irreps(irreps_hidden)
        self.irreps_out = o3.Irreps(irreps_out)
        # Only allowed irrep-to-irrep paths; bias only in even scalars.
        self.embedding = o3.Linear(self.irreps_in, self.irreps_hidden, biases=True)
        self.convolutions = nn.ModuleList([
            E3ConvLayer(self.irreps_hidden, self.irreps_hidden,
                        max_radius, num_basis) for _ in range(num_layers)
        ])
        self.output = o3.Linear(self.irreps_hidden, self.irreps_out, biases=True)

    def forward(self, node_features, pos, edge_index, batch):
        if pos.shape[0] == 0 or batch.numel() != pos.shape[0]:
            raise ValueError("Require nonempty graphs and one graph ID per node")
        src, dst = edge_index
        if torch.any(batch[src] != batch[dst]):
            raise ValueError("Edges must stay within a graph")
        h = self.embedding(node_features)
        for conv in self.convolutions:
            h = h + conv(h, pos, edge_index)
        h = self.output(h)
        # Pool removes node ordering; nontrivial output irreps still transform.
        n_graphs = int(batch.max().item()) + 1
        counts = torch.bincount(batch, minlength=n_graphs)
        if torch.any(counts == 0):
            raise ValueError("Graph IDs must be contiguous and graphs nonempty")
        pooled = h.new_zeros((n_graphs, h.shape[-1])).index_add(0, batch, h)
        return pooled / counts.to(dtype=h.dtype).unsqueeze(-1)


class E3ConvLayer(nn.Module):
    def __init__(self, irreps_in, irreps_out, max_radius, num_basis):
        super().__init__()
        self.irreps_out = o3.Irreps(irreps_out)
        self.irreps_sh = o3.Irreps.spherical_harmonics(lmax=2)
        self.tp = o3.FullyConnectedTensorProduct(
            irreps_in, self.irreps_sh, self.irreps_out, shared_weights=False
        )
        self.radial_net = FullyConnectedNet(
            [num_basis, 64, self.tp.weight_numel], act=torch.nn.functional.silu
        )
        self.num_basis = num_basis
        self.max_radius = max_radius

    def forward(self, node_features, pos, edge_index):
        src, dst = edge_index
        edge_vec = pos[dst] - pos[src]
        edge_length = edge_vec.norm(dim=-1, keepdim=True)
        if torch.any(edge_length == 0):
            raise ValueError("Exclude coincident endpoints before normalizing edges")
        edge_sh = o3.spherical_harmonics(
            self.irreps_sh, edge_vec, normalize=True, normalization="component"
        )
        centers = torch.linspace(0, self.max_radius, self.num_basis,
                                 device=pos.device, dtype=pos.dtype)
        basis = torch.exp(-((edge_length - centers) ** 2))
        # Scalar cutoff is zero outside the radius and preserves rotations.
        cutoff = (1 - edge_length / self.max_radius).clamp(min=0).square()
        weights = self.radial_net(basis) * cutoff
        messages = self.tp(node_features[src], edge_sh, weights)
        return messages.new_zeros(
            (pos.shape[0], self.irreps_out.dim)
        ).index_add(0, dst, messages)
```

Use the same floating dtype/device for model, features, and positions. Integer edges/graph IDs must be on the input device. The radial construction follows the representation contract in the [e3nn convolution guide](https://docs.e3nn.org/en/stable/guide/convolution.html); this example uses a simple Gaussian basis and scalar cutoff.

## Template 2: Discrete Group CNN (escnn)

For image classification with discrete rotation symmetry.

```python
from escnn import gspaces, nn as enn
import torch.nn as nn

class C4EquivariantCNN(nn.Module):
    """
    CNN equivariant to C4 (90-degree rotations).

    Symmetry: C4 = {0°, 90°, 180°, 270°}
    """

    def __init__(self, num_classes=10):
        super().__init__()

        # Define the group space: C4 acting on R2
        self.gspace = gspaces.rot2dOnR2(N=4)

        # Input: regular scalar field (grayscale image)
        in_type = enn.FieldType(
            self.gspace,
            [self.gspace.trivial_repr]  # 1 channel, trivial representation
        )

        # Feature types
        hidden1 = enn.FieldType(
            self.gspace,
            16 * [self.gspace.regular_repr]  # 16 regular feature fields
        )
        hidden2 = enn.FieldType(
            self.gspace,
            32 * [self.gspace.regular_repr]
        )
        hidden3 = enn.FieldType(
            self.gspace,
            64 * [self.gspace.regular_repr]
        )

        # Build equivariant network
        self.input_type = in_type

        self.block1 = enn.SequentialModule(
            enn.R2Conv(in_type, hidden1, kernel_size=5, padding=2),
            enn.InnerBatchNorm(hidden1),
            enn.ReLU(hidden1, inplace=True),
            enn.PointwiseMaxPool(hidden1, 2),
        )

        self.block2 = enn.SequentialModule(
            enn.R2Conv(hidden1, hidden2, kernel_size=5, padding=2),
            enn.InnerBatchNorm(hidden2),
            enn.ReLU(hidden2, inplace=True),
            enn.PointwiseMaxPool(hidden2, 2),
        )

        self.block3 = enn.SequentialModule(
            enn.R2Conv(hidden2, hidden3, kernel_size=5, padding=2),
            enn.InnerBatchNorm(hidden3),
            enn.ReLU(hidden3, inplace=True),
        )

        # Invariant pooling
        self.pool = enn.GroupPooling(hidden3)

        # Invariant output
        self.classifier = nn.Sequential(
            nn.AdaptiveAvgPool2d(1),
            nn.Flatten(),
            nn.Linear(64, num_classes),
        )

    def forward(self, x):
        # Wrap input as geometric tensor
        x = enn.GeometricTensor(x, self.input_type)

        # Equivariant convolutions
        x = self.block1(x)
        x = self.block2(x)
        x = self.block3(x)

        # Pool over group to get invariant features
        x = self.pool(x)

        # Standard classifier
        x = x.tensor  # Extract underlying tensor
        return self.classifier(x)
```

## Template 3: Permutation Invariant Set Network

For set-valued inputs with permutation symmetry.

```python
import torch
import torch.nn as nn

class DeepSets(nn.Module):
    """
    Permutation invariant network for sets (DeepSets).

    Symmetry: S_n (symmetric group, all permutations)
    """

    def __init__(
        self,
        input_dim,
        hidden_dim=64,
        output_dim=1,
        num_layers=3,
    ):
        super().__init__()

        # Per-element encoder (equivariant to permutation)
        encoder_layers = [nn.Linear(input_dim, hidden_dim), nn.ReLU()]
        for _ in range(num_layers - 1):
            encoder_layers.extend([
                nn.Linear(hidden_dim, hidden_dim),
                nn.ReLU()
            ])
        self.encoder = nn.Sequential(*encoder_layers)

        # Decoder after pooling (invariant)
        self.decoder = nn.Sequential(
            nn.Linear(hidden_dim, hidden_dim),
            nn.ReLU(),
            nn.Linear(hidden_dim, output_dim),
        )

    def forward(self, x):
        """
        Args:
            x: [B, N, D] set of N elements with D features

        Returns:
            [B, output_dim] set-level prediction
        """
        # Encode each element
        h = self.encoder(x)  # [B, N, hidden_dim]

        # Permutation-invariant aggregation (sum or mean)
        h = h.sum(dim=1)  # [B, hidden_dim]

        # Decode to output
        return self.decoder(h)


class SetTransformer(nn.Module):
    """
    Attention-based permutation invariant network.
    Attention-based interactions before pooling; capacity depends on configuration.
    """

    def __init__(self, input_dim, hidden_dim=64, output_dim=1, num_heads=4):
        super().__init__()

        self.embed = nn.Linear(input_dim, hidden_dim)

        # Self-attention blocks (permutation equivariant)
        self.attention1 = nn.MultiheadAttention(
            hidden_dim, num_heads, batch_first=True
        )
        self.attention2 = nn.MultiheadAttention(
            hidden_dim, num_heads, batch_first=True
        )

        # Layer norms
        self.ln1 = nn.LayerNorm(hidden_dim)
        self.ln2 = nn.LayerNorm(hidden_dim)

        # Pooling via attention to learned query
        self.pool_query = nn.Parameter(torch.randn(1, 1, hidden_dim))
        self.pool_attention = nn.MultiheadAttention(
            hidden_dim, num_heads, batch_first=True
        )

        # Output head
        self.output = nn.Linear(hidden_dim, output_dim)

    def forward(self, x):
        B = x.size(0)

        # Embed
        h = self.embed(x)

        # Self-attention (equivariant)
        h = h + self.attention1(h, h, h)[0]
        h = self.ln1(h)
        h = h + self.attention2(h, h, h)[0]
        h = self.ln2(h)

        # Pool via attention (invariant)
        query = self.pool_query.expand(B, -1, -1)
        pooled = self.pool_attention(query, h, h)[0].squeeze(1)

        return self.output(pooled)
```

## Template 4: Graph Neural Network (Permutation Equivariant)

```python
import torch
import torch.nn as nn
from torch_geometric.nn import MessagePassing, global_mean_pool

class EquivariantGNN(nn.Module):
    """
    Standard GNN equivariant to node permutations.

    Symmetry: S_n acting on nodes
    """

    def __init__(
        self,
        node_dim,
        edge_dim=0,
        hidden_dim=64,
        output_dim=1,
        num_layers=3,
        task='graph',  # 'graph' or 'node'
    ):
        super().__init__()

        self.task = task

        # Node embedding
        self.node_embed = nn.Linear(node_dim, hidden_dim)

        # Edge embedding (optional)
        self.edge_embed = nn.Linear(edge_dim, hidden_dim) if edge_dim > 0 else None

        # Message passing layers
        self.mp_layers = nn.ModuleList([
            MPLayer(hidden_dim, hidden_dim)
            for _ in range(num_layers)
        ])

        # Output
        self.output = nn.Sequential(
            nn.Linear(hidden_dim, hidden_dim),
            nn.ReLU(),
            nn.Linear(hidden_dim, output_dim),
        )

    def forward(self, x, edge_index, edge_attr=None, batch=None):
        # Embed nodes
        h = self.node_embed(x)

        # Embed edges if present
        e = self.edge_embed(edge_attr) if self.edge_embed and edge_attr is not None else None

        # Message passing
        for mp in self.mp_layers:
            h = mp(h, edge_index, e)

        # Task-specific output
        if self.task == 'graph':
            # Global pooling for graph-level prediction
            h = global_mean_pool(h, batch)
        # For node task, h stays as [N, hidden_dim]

        return self.output(h)


class MPLayer(MessagePassing):
    """Single message passing layer."""

    def __init__(self, in_dim, out_dim):
        super().__init__(aggr='add')

        self.mlp = nn.Sequential(
            nn.Linear(2 * in_dim, out_dim),
            nn.ReLU(),
            nn.Linear(out_dim, out_dim),
        )
        self.ln = nn.LayerNorm(out_dim)

    def forward(self, x, edge_index, edge_attr=None):
        out = self.propagate(edge_index, x=x, edge_attr=edge_attr)
        return self.ln(x + out)

    def message(self, x_i, x_j, edge_attr):
        # Edge embeddings are aligned with edge_index columns.
        neighbor = x_j if edge_attr is None else x_j + edge_attr
        return self.mlp(torch.cat([x_i, neighbor], dim=-1))
```

## Usage Notes

### Memory Efficiency
- Higher l irreps (l=3+) are expensive in e3nn
- Start with low l_max and increase if needed
- Use gradient checkpointing for deep networks

### Training Tips
- E(3) networks often need lower learning rates
- Data augmentation is still useful even with built-in equivariance
- Monitor equivariance error during training to catch bugs

### Testing
After implementation, use `model-equivariance-auditor` with explicit input/output actions and representative fixtures. Test nontrivial rotations/reflections/translations and node permutations as applicable, including graph batches and edge remapping. A sampled numerical pass is bounded evidence, not a universal proof or a prediction-quality assessment. Missing libraries or fixtures mean NOT_RUN, never PASS. The set/ordinary graph templates promise node-permutation symmetry only. For grid rotations, include padding, interpolation, stride, and pooling alignment in the actual tested action.
