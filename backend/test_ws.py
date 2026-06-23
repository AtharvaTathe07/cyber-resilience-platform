import asyncio
import json
import websockets

async def main():
    async with websockets.connect("ws://127.0.0.1:8000/ws/global") as ws:
        await ws.send(json.dumps({
            "event":"attack_detected",
            "node":"server_01",
            "risk":95
        }))

        msg = await ws.recv()
        print(msg)

asyncio.run(main())
