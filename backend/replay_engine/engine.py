import time

class AttackReplayEngine:
    def replay(self, attack_logs):
        timeline = []

        for event in attack_logs:
            timeline.append({
                "time": event["timestamp"],
                "node": event["node"],
                "state": event["state"]
            })
            time.sleep(0.1)

        return timeline
