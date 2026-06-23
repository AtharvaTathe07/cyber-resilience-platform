class GNNEngine:
    def predict(self, topology):
        # placeholder for trained GNN model
        return {node["id"]: node.get("risk", 0.5) for node in topology["nodes"]}
