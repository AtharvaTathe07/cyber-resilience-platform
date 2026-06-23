
class SOAREngine:

    def execute(self, alerts):

        actions = []



        for alert in alerts:

            if alert["severity"] == "CRITICAL":

                actions.append({

                    "action": "block_ip",

                    "target": alert["source"]

                })



            elif alert["severity"] == "HIGH":

                actions.append({

                    "action": "isolate_host",

                    "target": alert["host"]

                })



        return {

            "soar_actions": actions,

            "mode": "AUTOMATION_SIMULATION"

        }

