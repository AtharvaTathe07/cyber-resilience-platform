from fastapi import FastAPI

app = FastAPI(title="Account Monitoring Service")


@app.get("/")
def health():
    return {"status": "healthy"}


@app.get("/accounts")
def get_accounts():
    return [
        {
            "account_id": "ICICI-KHD-1001",
            "customer_name": "Rahul Sharma",
            "bank": "ICICI Bank",
            "branch": "Kharadi",
            "balance": 850000,
            "status": "Normal",
            "attack_type": None,
            "mitre_technique": None,
            "risk_score": 15
        },
        {
            "account_id": "SBI-HJW-1002",
            "customer_name": "Priya Patil",
            "bank": "State Bank of India",
            "branch": "Hinjewadi",
            "balance": 420000,
            "status": "Suspicious",
            "attack_type": "Phishing",
            "mitre_technique": "T1566",
            "risk_score": 67
        },
        {
            "account_id": "KOTAK-BNR-1003",
            "customer_name": "Amit Kulkarni",
            "bank": "Kotak Mahindra Bank",
            "branch": "Baner",
            "balance": 1200000,
            "status": "Under Attack",
            "attack_type": "Credential Theft",
            "mitre_technique": "T1110",
            "risk_score": 91
        },
        {
            "account_id": "BOB-VMN-1004",
            "customer_name": "Sneha Deshmukh",
            "bank": "Bank of Baroda",
            "branch": "Viman Nagar",
            "balance": 630000,
            "status": "Normal",
            "attack_type": None,
            "mitre_technique": None,
            "risk_score": 18
        },
        {
            "account_id": "BOM-KTR-1005",
            "customer_name": "Rohit Jadhav",
            "bank": "Bank of Maharashtra",
            "branch": "Kothrud",
            "balance": 970000,
            "status": "Under Attack",
            "attack_type": "Account Takeover",
            "mitre_technique": "T1078",
            "risk_score": 95
        }
    ]
