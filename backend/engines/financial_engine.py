class FinancialImpactEngine:
    def __init__(self):
        pass

    def calculate(self, propagation_map, asset_values):
        total_loss = 0

        for node, prob in propagation_map.items():
            value = asset_values.get(node, 10000)
            total_loss += value * prob

        return {
            "estimated_loss": round(total_loss, 2),
            "risk_adjusted_loss": round(total_loss * 1.2, 2)
        }
