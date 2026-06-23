class AttackAgent:
    def evaluate(self, propagation):
        return {
            "intent": "ATTACK",
            "critical_path": max(propagation.items(), key=lambda x: x[1])[0],
            "severity": "HIGH"
        }


class DefenseAgent:
    def evaluate(self, propagation):
        sorted_nodes = sorted(propagation.items(), key=lambda x: x[1], reverse=True)

        return {
            "intent": "DEFENSE",
            "isolation_candidates": [n[0] for n in sorted_nodes[:3]],
            "recommended_action": "ISOLATE_CRITICAL_NODES"
        }


class MultiAgentSOC:
    def __init__(self):
        self.attack = AttackAgent()
        self.defense = DefenseAgent()

    def analyze(self, propagation):
        return {
            "attack_view": self.attack.evaluate(propagation),
            "defense_view": self.defense.evaluate(propagation)
        }
