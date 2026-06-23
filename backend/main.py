from fastapi import FastAPI, WebSocket
from typing import List

app = FastAPI(title="SOC REALTIME SYSTEM")

class Manager:
    def __init__(self):
        self.connections: List[WebSocket] = []

    async def connect(self, ws: WebSocket):
        await ws.accept()
        self.connections.append(ws)

    def disconnect(self, ws: WebSocket):
        if ws in self.connections:
            self.connections.remove(ws)

    async def broadcast(self, msg: dict):
        dead = []
        for c in self.connections:
            try:
                await c.send_json(msg)
            except:
                dead.append(c)

        for d in dead:
            self.disconnect(d)

manager = Manager()

@app.get("/health")
def health():
    return {"status": "OK"}

@app.websocket("/ws/global")
async def ws_global(ws: WebSocket):
    await manager.connect(ws)
    try:
        while True:
            data = await ws.receive_json()
            await manager.broadcast({"type": "event", "data": data})
    except:
        manager.disconnect(ws)
