from fastapi import Body
import requests
from fastapi import FastAPI

app = FastAPI(title="Cyber Resilience API Gateway")


@app.get("/")
def health():
    return {
        "status": "healthy",
        "service": "api-gateway"
    }


@app.get("/api/resilience-score")
def resilience_score():
    import requests

    response = requests.get(
        "http://localhost:8001/score"
    )

    return response.json()

@app.get("/api/threats")
def get_threats():
    response = requests.get(
        "http://localhost:8002/threats"
    )
    return response.json()

@app.get("/api/human-risk")
def get_human_risk():
    response = requests.get(
        "http://localhost:8003/risk"
    )
    return response.json()
@app.post("/api/simulate")
def simulate(payload: dict = Body(...)):
    response = requests.post(
        "http://localhost:8004/simulate",
        json=payload
    )

    return response.json()
from fastapi import Body

@app.post("/api/simulate")
def simulate(payload: dict = Body(...)):
    response = requests.post(
        "http://localhost:8004/simulate",
        json=payload
    )

    return response.json()
@app.get("/api/accounts")
def get_accounts():
    response = requests.get(
        "http://localhost:8005/accounts"
    )

    return response.json()

@app.get("/api/topology")
def get_topology():
    response = requests.get(
        "http://localhost:8006/topology"
    )
    return response.json()


@app.post("/api/financial-impact")
def financial_impact(payload: dict = Body(...)):
    response = requests.post(
        "http://localhost:8007/impact",
        json=payload
    )
    return response.json()


@app.post("/api/recovery-plan")
def recovery_plan(payload: dict = Body(...)):
    response = requests.post(
        "http://localhost:8008/recovery-plan",
        json=payload
    )
    return response.json()

@app.get("/api/cyber-dna")
def get_cyber_dna():
    response = requests.get(
        "http://localhost:8009/cyber-dna"
    )
    return response.json()
@app.post("/api/copilot")
def ai_copilot(payload: dict):
    response = requests.post(
        "http://localhost:8010/copilot",
        json=payload
    )
    return response.json()
