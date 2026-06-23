from fastapi import FastAPI
import requests

app = FastAPI(title="Threat Intelligence Engine")

CISA_URL = "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
NVD_URL = "https://services.nvd.nist.gov/rest/json/cves/2.0?resultsPerPage=10"

@app.get("/")
def health():
    return {
        "service": "attack-intelligence",
        "status": "healthy",
        "sources": ["CISA", "NVD", "MITRE ATT&CK"]
    }

@app.get("/threats")
def threats():

    try:
        cisa = requests.get(CISA_URL, timeout=15).json()
        kev_count = len(cisa.get("vulnerabilities", []))
        latest = cisa.get("vulnerabilities", [])[:5]
    except:
        kev_count = 0
        latest = []

    try:
        nvd = requests.get(NVD_URL, timeout=15).json()
        nvd_count = nvd.get("totalResults", 0)
    except:
        nvd_count = 0

    mitre_mapping = [
        {
            "technique":"T1566",
            "name":"Phishing",
            "risk":"High"
        },
        {
            "technique":"T1110",
            "name":"Credential Access",
            "risk":"Critical"
        },
        {
            "technique":"T1078",
            "name":"Valid Accounts",
            "risk":"Critical"
        },
        {
            "technique":"T1021",
            "name":"Lateral Movement",
            "risk":"Medium"
        }
    ]

    return {
        "cisa_kev_count": kev_count,
        "nvd_total_results": nvd_count,
        "latest_cisa_vulnerabilities": latest,
        "mitre_attack_mapping": mitre_mapping
    }
