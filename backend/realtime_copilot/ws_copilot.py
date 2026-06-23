from fastapi import FastAPI, WebSocket
import json
import asyncio

from copilot.orchestrator import AICopilotOrchestrator

app = FastAPI(title="Real-Time SOC Copilot")

copilot = AICopilotOrchestrator()


@app.websocket("/ws/copilot")
async def copilot_stream(websocket: WebSocket):
    await websocket.accept()

    await websocket.send_json({
        "status": "connected",
        "message": "AI Copilot streaming initialized"
    })

    while True:
        try:
            data = await websocket.receive_text()
            payload = json.loads(data)

            question = payload.get("question", "")
            start_node = payload.get("start_node")

            # STEP 1: Send acknowledgment
            await websocket.send_json({
                "stage": "intent_analysis",
                "status": "processing",
                "input": question
            })

            await asyncio.sleep(0.3)

            # STEP 2: Run Copilot reasoning
            result = copilot.analyze(question, start_node)

            await websocket.send_json({
                "stage": "propagation_analysis",
                "data": result["propagation_summary"]
            })

            await asyncio.sleep(0.3)

            await websocket.send_json({
                "stage": "financial_impact",
                "data": result["financial_impact"]
            })

            await asyncio.sleep(0.3)

            await websocket.send_json({
                "stage": "recovery_plan",
                "data": result["recovery_plan"]
            })

            await asyncio.sleep(0.3)

            await websocket.send_json({
                "stage": "cyber_dna_score",
                "data": result["cyber_dna"]
            })

            await asyncio.sleep(0.3)

            await websocket.send_json({
                "stage": "final_insight",
                "data": result["insight"],
                "full_result": result
            })

        except Exception as e:
            await websocket.send_json({
                "stage": "error",
                "message": str(e)
            })
