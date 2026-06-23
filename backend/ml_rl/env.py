import random

class SOCEnv:
    def __init__(self):
        self.state = {}

    def reset(self):
        self.state = {"risk": random.random()}
        return self.state

    def step(self, action):
        risk = self.state["risk"]

        if action == "ISOLATE":
            reward = 10 if risk > 0.7 else -5
        elif action == "MONITOR":
            reward = 2
        else:
            reward = -1

        self.state["risk"] = max(0, risk - random.random()*0.3)

        done = self.state["risk"] < 0.1

        return self.state, reward, done
