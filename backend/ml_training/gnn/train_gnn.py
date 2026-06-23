import torch
import torch.nn as nn
from torch_geometric.nn import GCNConv

class GNN(nn.Module):
    def __init__(self, in_dim):
        super().__init__()
        self.conv1 = GCNConv(in_dim, 32)
        self.conv2 = GCNConv(32, 16)
        self.out = nn.Linear(16, 1)

    def forward(self, x, edge_index):
        x = self.conv1(x, edge_index).relu()
        x = self.conv2(x, edge_index).relu()
        return torch.sigmoid(self.out(x))


def train(model, data):
    optimizer = torch.optim.Adam(model.parameters(), lr=0.01)
    loss_fn = nn.BCELoss()

    for epoch in range(10):
        optimizer.zero_grad()

        out = model(data.x, data.edge_index).squeeze()
        loss = loss_fn(out, data.y.float())

        loss.backward()
        optimizer.step()

        print("epoch", epoch, "loss", loss.item())
