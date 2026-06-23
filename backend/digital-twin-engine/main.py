from fastapi import FastAPI

app = FastAPI(title="Digital Twin Engine")


@app.get("/")
def health():
    return {
        "service": "digital-twin-engine",
        "status": "healthy"
    }


@app.get("/topology")
def topology():
    return {
        "branches": [
            {
                "name": "Kharadi",
                "criticality": "High",
                "connected_to": ["Baner", "Hinjewadi"],
                "assets": 152
            },
            {
                "name": "Baner",
                "criticality": "Medium",
                "connected_to": ["Kharadi", "Viman Nagar"],
                "assets": 101
            },
            {
                "name": "Hinjewadi",
                "criticality": "Critical",
                "connected_to": ["Kharadi", "Kothrud"],
                "assets": 207
            },
            {
                "name": "Viman Nagar",
                "criticality": "Medium",
                "connected_to": ["Baner"],
                "assets": 88
            },
            {
                "name": "Kothrud",
                "criticality": "High",
                "connected_to": ["Hinjewadi"],
                "assets": 121
            }
        ]
    }
