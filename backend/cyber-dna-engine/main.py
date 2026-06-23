from fastapi import FastAPI
import requests

app = FastAPI(title="Cyber Resilience DNA Engine")

@app.get("/")
def health():
    return {
        "service": "cyber-dna-engine",
        "status": "healthy"
    }

@app.get("/cyber-dna")
def cyber_dna():

    score = {
        "resilience_dna_score": 85.8,
        "recovery_capability": 91,
        "threat_exposure": 84,
        "human_risk": 82,
        "financial_resilience": 88
    }

    try:
        accounts = requests.get(
            "http://localhost:8005/accounts",
            timeout=5
        ).json()

        avg_risk = sum(
            a["risk_score"] for a in accounts
        ) / len(accounts)

    except Exception:
        avg_risk = 50

    cyber_dna_score = round(
        (
            score["resilience_dna_score"] +
            score["recovery_capability"] +
            score["financial_resilience"] -
            avg_risk
        ) / 3,
        2
    )

    grade = (
        "A+" if cyber_dna_score >= 95 else
        "A" if cyber_dna_score >= 85 else
        "B" if cyber_dna_score >= 75 else
        "C"
    )

    return {
        "cyber_dna_score": cyber_dna_score,
        "grade": grade,
        "threat_exposure": score["threat_exposure"],
        "human_risk": score["human_risk"],
        "financial_resilience": score["financial_resilience"],
        "recovery_capability": score["recovery_capability"],
        "average_account_risk": round(avg_risk, 2)
    }
