import asyncio
import websockets
import json

async def run():
    uri = "ws://localhost:8000/ws/copilot"

    async with websockets.connect(uri) as websocket:

        await websocket.send(json.dumps({
            "question": "Which account is under attack?",
            "start_node": "user_1"
        }))

        while True:
            response = await websocket.recv()
            print("STREAM:", response)

asyncio.run(run())
