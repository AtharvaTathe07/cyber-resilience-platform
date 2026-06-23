from fastapi import WebSocket

class EventBus:

    async def stream(self, ws: WebSocket, events):

        await ws.accept()

        for e in events:
            await ws.send_json({
                "event": e
            })
