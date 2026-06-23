class RLEngine:
    def decide(self, risk_map):

        actions = []

        for node, risk in risk_map.items():

            if risk > 0.8:
                actions.append({"node": node, "action": "ISOLATE"})
            elif risk > 0.5:
                actions.append({"node": node, "action": "MONITOR"})

        return actions
