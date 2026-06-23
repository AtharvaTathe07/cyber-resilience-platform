from fastapi import FastAPI, WebSocket
import asyncio
import json

from copilot.orchestrator import AICopilotOrchestrator
from agents.multi_agent import MultiAgentSOC
from mitre_stream.mapper import MITREMapper

app = FastAPI()

copilot = AICopilotOrchestrator()
agents = MultiAgentSOC()
mitre = MITREMapper()


@app.websocket("/ws/soc")
async def soc_stream(ws: WebSocket):
    await ws.accept()

    await ws.send_json({"status": "SOC_STREAM_CONNECTED"})

    while True:
        try:
            data = await ws.receive_text()
            payload = json.loads(data)

            question = payload.get("question")
            start_node = payload.get("start_node", "user_1")

            # STEP 1: COPILOT CORE ANALYSIS
            result = copilot.analyze(question, start_node)

            propagation = result["propagation_summary"]

            # STEP 2: MULTI-AGENT DECISION
            agent_output = agents.analyze(propagation)

            # STEP 3: MITRE MAPPING
            mitre_output = mitre.map(propagation)

            # STEP 4: STREAM ATTACK GRAPH UPDATES
            for node, risk in propagation.items():

                await ws.send_json({
                    "type": "node_update",
                    "node": node,
                    "risk": risk,
                    "color": "RED" if risk > 0.7 else "YELLOW"
                })

                await asyncio.sleep(0.2)

            # STEP 5: STREAM AGENT RESULTS
            await ws.send_json({
                "type": "multi_agent",
                "data": agent_output
            })

            # STEP 6: MITRE STREAM
            await ws.send_json({
                "type": "mitre_mapping",
                "data": mitre_output
            })

            # STEP 7: FINAL INSIGHT
            await ws.send_json({
                "type": "final_insight",
                "data": result["insight"]
            })

        except Exception as e:
            await ws.send_json({
                "type": "error",
                "message": str(e)
            })
