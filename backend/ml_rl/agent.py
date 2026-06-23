import random

class QAgent:
    def __init__(self):
        self.q = {}

    def act(self, state):
        return random.choice(["ISOLATE", "MONITOR", "IGNORE"])

    def learn(self, reward):
        pass
