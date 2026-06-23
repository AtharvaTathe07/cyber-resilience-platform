class RecoveryPlanner:
    def generate_plan(self, propagation_map):
        sorted_nodes = sorted(propagation_map.items(), key=lambda x: x[1], reverse=True)

        plan = []
        for node, risk in sorted_nodes[:5]:
            plan.append({
                "action": f"isolate {node}",
                "priority": "HIGH" if risk > 0.7 else "MEDIUM"
            })

        return {
            "recovery_steps": plan,
            "estimated_recovery_time_hours": len(plan) * 2
        }
