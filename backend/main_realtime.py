from fastapi import FastAPI
from realtime_hub.broadcast import app as ws_app

app = FastAPI(title="SOC Backend")

# attach websocket hub
app.mount("/", ws_app)


@app.get("/health")
def health():
    return {"status": "SOC_REALTIME_RUNNING"}
