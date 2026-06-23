from fastapi import FastAPI

app = FastAPI(title="Financial Impact Engine")

ATTACK_COST = {
    "Ransomware": {
        "downtime_per_hour": 250000,
        "recovery_cost": 1800000,
        "regulatory_risk": "HIGH"
    },
    "Phishing": {
        "downtime_per_hour": 120000,
        "recovery_cost": 650000,
        "regulatory_risk": "MEDIUM"
    },
    "Insider Threat": {
        "downtime_per_hour": 200000,
        "recovery_cost": 1200000,
        "regulatory_risk": "HIGH"
    },
    "DDoS": {
        "downtime_per_hour": 150000,
        "recovery_cost": 850000,
        "regulatory_risk": "MEDIUM"
    }
}


@app.get("/")
def health():
    return {
        "service": "financial-impact-engine",
        "status": "healthy"
    }


@app.post("/impact")
def impact(payload: dict):

    attack_type = payload.get("attack_type", "Ransomware")
    downtime = int(payload.get("downtime_hours", 8))

    model = ATTACK_COST.get(
        attack_type,
        ATTACK_COST["Ransomware"]
    )

    downtime_cost = (
        downtime *
        model["downtime_per_hour"]
    )

    total_cost = (
        downtime_cost +
        model["recovery_cost"]
    )

    affected_accounts = downtime * 1200

    return {
        "attack_type": attack_type,
        "affected_accounts": affected_accounts,
        "estimated_downtime_hours": downtime,
        "downtime_cost": downtime_cost,
        "recovery_cost": model["recovery_cost"],
        "total_financial_impact": total_cost,
        "regulatory_risk": model["regulatory_risk"]
    }
