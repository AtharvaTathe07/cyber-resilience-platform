from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
import time

app = FastAPI(title="Enterprise SOC Gateway")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# simple request tracing (enterprise requirement)
@app.middleware("http")
async def add_trace(request: Request, call_next):
    start = time.time()
    response = await call_next(request)
    response.headers["X-Trace-Time"] = str(time.time() - start)
    return response


@app.get("/health")
def health():
    return {"status": "SOC_GATEWAY_RUNNING"}
