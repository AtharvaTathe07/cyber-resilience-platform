MITRE_MAP = {
    "user_compromise": "T1078",
    "lateral_movement": "T1021",
    "data_exfiltration": "T1041",
    "privilege_escalation": "T1068"
}

class MITREMapper:
    def map(self, propagation):
        mapped = []

        for node, risk in propagation.items():
            if risk > 0.7:
                mapped.append({
                    "node": node,
                    "technique": MITRE_MAP.get("lateral_movement"),
                    "risk": risk
                })

        return mapped
