from fastapi import FastAPI

app = FastAPI(title="Cyber Resilience DNA Engine")


@app.get("/")
def health():
    return {
        "service": "resilience-dna-engine",
        "status": "healthy"
    }


@app.get("/score")
def calculate_score():

    recovery_capability = 91
    threat_exposure = 84
    human_risk = 82
    financial_resilience = 88
    infrastructure_dependency = 79

    dna_score = round(
        (
            recovery_capability * 0.30
            + threat_exposure * 0.25
            + human_risk * 0.20
            + financial_resilience * 0.15
            + infrastructure_dependency * 0.10
        ),
        2
    )

    return {
        "resilience_dna_score": dna_score,
        "recovery_capability": recovery_capability,
        "threat_exposure": threat_exposure,
        "human_risk": human_risk,
        "financial_resilience": financial_resilience,
        "infrastructure_dependency": infrastructure_dependency,
        "risk_grade": (
            "A"
            if dna_score >= 90
            else "B"
            if dna_score >= 80
            else "C"
        )
    }
