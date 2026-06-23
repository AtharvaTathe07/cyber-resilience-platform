from fastapi import FastAPI

app = FastAPI(title="Predictive Attack Propagation Engine")


ATTACK_PATHS = {
    "Ransomware": [
        "Initial Access",
        "Privilege Escalation",
        "Lateral Movement",
        "Domain Compromise",
        "Business Disruption"
    ],
    "Phishing": [
        "Email Delivery",
        "Credential Harvesting",
        "Account Takeover",
        "Data Access"
    ],
    "Insider Threat": [
        "Privilege Abuse",
        "Sensitive Access",
        "Data Exfiltration"
    ]
}


@app.get("/")
def health():
    return {
        "service": "predictive-propagation-engine",
        "status": "healthy"
    }


@app.post("/simulate")
def simulate(payload: dict):

    attack_type = payload.get("attack_type", "Ransomware")

    propagation_path = ATTACK_PATHS.get(
        attack_type,
        ATTACK_PATHS["Ransomware"]
    )

    impacted_assets = len(propagation_path) * 27

    projected_downtime_hours = len(propagation_path) * 4

    predicted_score = max(
        100 - (len(propagation_path) * 8),
        40
    )

    return {
        "attack_type": attack_type,
        "propagation_path": propagation_path,
        "impacted_assets": impacted_assets,
        "projected_downtime_hours": projected_downtime_hours,
        "predicted_resilience_score": predicted_score
    }
