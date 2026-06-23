class CyberDNAEngine:
    def compute_score(self, propagation_map, financial_impact):
        avg_risk = sum(propagation_map.values()) / max(len(propagation_map), 1)
        loss = financial_impact.get("estimated_loss", 0)

        score = 100 - (avg_risk * 60) - (loss / 100000)

        return {
            "resilience_dna_score": round(max(min(score, 100), 0), 2),
            "risk_grade": "A" if score > 80 else "B" if score > 60 else "C"
        }
