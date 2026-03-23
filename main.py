from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from models import AgentRunRequest, AgentRunResponse
from gateway import process_run
from db import init_db, list_runs, get_run, delete_all_runs

app = FastAPI(title="Agentrail API", version="0.1.0")

# Allow frontend to talk to backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
def startup():
    init_db()

@app.get("/")
def root():
    return {"message": "Agentrail API is running"}

@app.post("/run-agent", response_model=AgentRunResponse)
def run_agent(data: AgentRunRequest):
    result = process_run(data)
    return result

@app.get("/runs")
def runs():
    items = list_runs()
    return [
        {
            "id": r.id,
            "prompt": r.prompt,
            "tool": r.tool,
            "model": r.model,
            "actor": r.actor,
            "status": r.status,
            "reason": r.reason,
            "output": r.output,
        }
        for r in items
    ]

@app.get("/runs/{run_id}")
def run_detail(run_id: int):
    r = get_run(run_id)
    if not r:
        raise HTTPException(status_code=404, detail="Run not found")

    return {
        "id": r.id,
        "prompt": r.prompt,
        "tool": r.tool,
        "model": r.model,
        "actor": r.actor,
        "status": r.status,
        "reason": r.reason,
        "output": r.output,
    }

@app.post("/replay/{run_id}")
def replay(run_id: int):
    r = get_run(run_id)
    if not r:
        raise HTTPException(status_code=404, detail="Run not found")

    replay_data = AgentRunRequest(
        prompt=r.prompt,
        tool=r.tool,
        model=r.model,
        actor=r.actor,
    )

    result = process_run(replay_data)

    return {
        "original_run_id": run_id,
        "replay_result": result,
    }

@app.delete("/runs")
def clear_runs():
    delete_all_runs()
    return {"message": "All runs deleted"}
