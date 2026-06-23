from fastapi import FastAPI
from pydantic import BaseModel
import requests

app = FastAPI(title="AI Cyber Copilot")

class Query(BaseModel):
    question: str

@app.get("/")
def health():
    return {
        "service": "ai-copilot",
        "status": "healthy"
    }

@app.post("/copilot")
def copilot(query: Query):

    try:
        score = requests.get(
            "http://localhost:8000/api/resilience-score",
            timeout=5
        ).json()

        accounts = requests.get(
            "http://localhost:8000/api/accounts",
            timeout=5
        ).json()

        threats = requests.get(
            "http://localhost:8000/api/threats",
            timeout=5
        ).json()

        q = query.question.lower()

        if "highest risk" in q:
            account = max(accounts, key=lambda x: x["risk_score"])

            return {
                "answer":
                f'Highest risk account is {account["customer_name"]} '
                f'at {account["bank"]} with risk score '
                f'{account["risk_score"]}.'
            }

        if "resilience" in q:
            return {
                "answer":
                f'Current resilience score is '
                f'{score["resilience_dna_score"]} '
                f'with grade {score["risk_grade"]}.'
            }

        if "threat" in q:
            return {
                "answer":
                f'CISA KEV contains '
                f'{threats["cisa_kev_count"]} '
                f'known exploited vulnerabilities.'
            }

        return {
            "answer":
            "I can answer questions about resilience, threats, accounts, recovery and cyber risk."
        }

    except Exception as e:
        return {
            "answer": str(e)
        }
