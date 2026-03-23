from pydantic import BaseModel
from typing import Optional


class AgentRunRequest(BaseModel):
    prompt: str
    tool: Optional[str] = "default"
    model: Optional[str] = "demo-model"
    actor: Optional[str] = "demo-user"


class AgentRunResponse(BaseModel):
    status: str
    reason: str
    output: str
    run_id: int

