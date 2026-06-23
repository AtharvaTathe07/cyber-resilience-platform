from fastapi import FastAPI

app = FastAPI(title="Human Risk Engine")


@app.get("/")
def health():
    return {
        "service": "human-risk-engine",
        "status": "healthy"
    }


@app.get("/risk")
def risk():
    return {
        "human_risk_score": 82,
        "phishing_susceptibility": 71,
        "training_completion": 94,
        "privileged_users": 48
    }

