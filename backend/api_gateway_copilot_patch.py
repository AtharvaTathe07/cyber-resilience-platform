from fastapi import FastAPI
import requests

app = FastAPI()

COPILOT_URL = "http://localhost:8010/copilot"

@app.post("/api/copilot")
def gateway_copilot(payload: dict):
    response = requests.post(COPILOT_URL, json=payload, timeout=10)
    return response.json()
