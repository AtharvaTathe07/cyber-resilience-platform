from fastapi import FastAPI

app = FastAPI(title="AI Recovery Planner")


PLAYBOOKS = {
    "Ransomware": {
        "steps": [
            "Isolate affected systems",
            "Disable lateral movement channels",
            "Identify ransomware variant",
            "Restore from clean backups",
            "Validate integrity",
            "Reconnect production services"
        ],
        "recovery_hours": 12,
        "confidence": 91
    },
    "Phishing": {
        "steps": [
            "Reset compromised accounts",
            "Force MFA re-enrollment",
            "Block malicious domains",
            "Review mailbox activity",
            "Validate user accounts"
        ],
        "recovery_hours": 4,
        "confidence": 96
    },
    "Insider Threat": {
        "steps": [
            "Disable privileged access",
            "Collect audit evidence",
            "Review exfiltration activity",
            "Revoke credentials",
            "Restore trust boundaries"
        ],
        "recovery_hours": 8,
        "confidence": 89
    },
    "DDoS": {
        "steps": [
            "Activate mitigation controls",
            "Rate limit traffic",
            "Enable CDN protection",
            "Validate service availability",
            "Restore normal routing"
        ],
        "recovery_hours": 3,
        "confidence": 97
    }
}


@app.get("/")
def health():
    return {
        "service": "recovery-engine",
        "status": "healthy"
    }


@app.post("/recovery-plan")
def recovery_plan(payload: dict):

    attack_type = payload.get(
        "attack_type",
        "Ransomware"
    )

    plan = PLAYBOOKS.get(
        attack_type,
        PLAYBOOKS["Ransomware"]
    )

    return {
        "attack_type": attack_type,
        "recommended_actions": plan["steps"],
        "estimated_recovery_hours": plan["recovery_hours"],
        "recovery_confidence": plan["confidence"]
    }
