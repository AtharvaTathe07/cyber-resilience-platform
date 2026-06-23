from fastapi import WebSocket
import json

class DashboardStream:
    async def stream(self, ws: WebSocket, data_stream):
        await ws.accept()

        for event in data_stream:
            await ws.send_json({
                "type": "attack_replay",
                "data": event
            })
