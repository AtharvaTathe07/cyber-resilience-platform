from fastapi import FastAPI, WebSocket
from typing import List

app = FastAPI(title="SOC Real-Time Global Hub")

class ConnectionManager:
    def __init__(self):
        self.active_connections: List[WebSocket] = []

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)

    def disconnect(self, websocket: WebSocket):
        if websocket in self.active_connections:
            self.active_connections.remove(websocket)

    async def broadcast(self, message: dict):
        dead = []
        for conn in self.active_connections:
            try:
                await conn.send_json(message)
            except:
                dead.append(conn)

        for d in dead:
            self.disconnect(d)


manager = ConnectionManager()


@app.websocket("/ws/global")
async def global_socket(websocket: WebSocket):
    await manager.connect(websocket)

    try:
        while True:
            data = await websocket.receive_json()

            # broadcast user actions to ALL dashboards
            await manager.broadcast({
                "type": "user_event",
                "data": data
            })

    except:
        manager.disconnect(websocket)
