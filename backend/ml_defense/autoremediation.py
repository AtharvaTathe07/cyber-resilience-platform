class AutoRemediationEngine:
    def __init__(self):
        self.actions = []

    def decide(self, risk_map):
        actions = []

        for node, risk in risk_map.items():

            if risk > 0.85:
                actions.append({
                    "node": node,
                    "action": "ISOLATE_NODE",
                    "priority": "CRITICAL"
                })

            elif risk > 0.6:
                actions.append({
                    "node": node,
                    "action": "LIMIT_ACCESS",
                    "priority": "HIGH"
                })

            elif risk > 0.4:
                actions.append({
                    "node": node,
                    "action": "INCREASE_MONITORING",
                    "priority": "MEDIUM"
                })

        return actions

    def simulate_execute(self, actions):
        # SAFE MODE (NO REAL SYSTEM CHANGES)
        return {
            "mode": "SIMULATION_ONLY",
            "executed_actions": actions,
            "note": "No real system modified"
        }
