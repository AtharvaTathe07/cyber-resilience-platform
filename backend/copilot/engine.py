from ml.gnn import GNNEngine
from ml.rl import RLEngine
from soar.engine import SOAREngine

class SOCCopilot:
    def __init__(self):
        self.gnn = GNNEngine()
        self.rl = RLEngine()
        self.soar = SOAREngine()

    def analyze(self, topology, logs):

        risk_map = self.gnn.predict(topology)

        defense_action = self.rl.decide(risk_map)

        soar_actions = self.soar.execute(logs)

        return {
            "risk_map": risk_map,
            "defense_decision": defense_action,
            "soar_actions": soar_actions,
            "insight": self._generate_insight(risk_map)
        }

    def _generate_insight(self, risk_map):
        max_node = max(risk_map, key=risk_map.get)
        return f"Critical exposure detected at {max_node}"
