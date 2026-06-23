import requests
import time

class LiveIngestor:
    def __init__(self, source_url):
        self.source_url = source_url

    def fetch(self):
        return requests.get(self.source_url, timeout=5).json()

    def stream(self, callback):
        while True:
            data = self.fetch()
            callback(data)
            time.sleep(5)
