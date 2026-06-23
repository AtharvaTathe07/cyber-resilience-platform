from fastapi import FastAPI
from pydantic import BaseModel
from copilot.orchestrator import AICopilotOrchestrator

app = FastAPI(title="AI SOC Copilot Orchestrator")

copilot = AICopilotOrchestrator()

class CopilotRequest(BaseModel):
    question: str
    start_node: str | None = None

@app.post("/copilot")
def run_copilot(req: CopilotRequest):
    return copilot.analyze(req.question, req.start_node)
