import torch
import torch.nn as nn
import torch.nn.functional as F
import networkx as nx

class GNNLayer(nn.Module):
    def __init__(self, in_features, out_features):
        super().__init__()
        self.linear = nn.Linear(in_features, out_features)

    def forward(self, x, adj):
        x = torch.matmul(adj, x)
        x = self.linear(x)
        return F.relu(x)


class AttackGNN(nn.Module):
    def __init__(self, num_features):
        super().__init__()
        self.layer1 = GNNLayer(num_features, 16)
        self.layer2 = GNNLayer(16, 8)
        self.out = nn.Linear(8, 1)

    def forward(self, x, adj):
        x = self.layer1(x, adj)
        x = self.layer2(x, adj)
        return torch.sigmoid(self.out(x))


class GNNPropagationEngine:
    def __init__(self):
        self.model = AttackGNN(num_features=4)

    def build_graph(self, topology):
        G = nx.DiGraph()

        for n in topology["nodes"]:
            G.add_node(n["id"], features=n["features"])

        for e in topology["edges"]:
            G.add_edge(e["from"], e["to"])

        return G

    def to_tensor(self, G):
        nodes = list(G.nodes())
        idx = {n:i for i,n in enumerate(nodes)}

        x = []
        for n in nodes:
            x.append(G.nodes[n].get("features", [0.5,0.5,0.5,0.5]))

        x = torch.tensor(x, dtype=torch.float)

        adj = torch.zeros((len(nodes), len(nodes)))

        for a,b in G.edges():
            adj[idx[a]][idx[b]] = 1

        return x, adj, nodes

    def predict(self, topology):
        G = self.build_graph(topology)
        x, adj, nodes = self.to_tensor(G)

        with torch.no_grad():
            scores = self.model(x, adj).squeeze()

        return {
            nodes[i]: float(scores[i])
            for i in range(len(nodes))
        }
