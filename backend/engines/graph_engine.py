import networkx as nx
import requests

class AttackPropagationEngine:
    def __init__(self):
        self.graph = nx.DiGraph()

    def load_live_topology(self, url):
        data = requests.get(url, timeout=5).json()
        for node in data.get("nodes", []):
            self.graph.add_node(node["id"], **node)

        for edge in data.get("edges", []):
            self.graph.add_edge(edge["from"], edge["to"], weight=edge["probability"])

    def predict_propagation(self, start_node, threshold=0.2):
        visited = {}
        queue = [(start_node, 1.0)]

        while queue:
            node, prob = queue.pop(0)
            visited[node] = prob

            for neighbor in self.graph.neighbors(node):
                edge_w = self.graph[node][neighbor]["weight"]
                node_risk = self.graph.nodes[neighbor].get("risk_score", 0.5)

                new_prob = prob * edge_w * node_risk

                if new_prob > threshold:
                    queue.append((neighbor, new_prob))

        return visited
