class SOAREngine:
    def execute(self, logs):

        actions = []

        for log in logs:

            if log.get("severity") == "CRITICAL":
                actions.append({
                    "action": "block_ip",
                    "target": log.get("ip")
                })

            if log.get("type") == "lateral_movement":
                actions.append({
                    "action": "isolate_host",
                    "target": log.get("host")
                })

        return actions
