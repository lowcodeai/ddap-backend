from fastapi import APIRouter, Depends
from pydantic import BaseModel
from enum import Enum
from src.services.orchestrator import MultiAgentOrchestrator
from src.api.dependency import get_orchestrator

class ChatType(str, Enum):
    problem_definition = "PROBLEM_DEFINITION"
    compute_specification = "COMPUTE_SPECIFICATION"
    preprocessing_generation = "PREPROCESSING_GENERATION"
    pipeline_generation = "PIPELINE_GENERATION"
    code_generation = "CODE_GENERATION"
    repair_code = "REPAIR_CODE"

class ChatRequest(BaseModel):
    conversation_id: str
    message: str
    type: ChatType

# --- Router (equivalent to @RestController) ---
router = APIRouter(prefix="/chat", tags=["agents"])


@router.post("/problem")
def problem_definition(
    request: ChatRequest, 
    orchestrator: MultiAgentOrchestrator = Depends(get_orchestrator)
    ):
    
    return orchestrator.execute(request.message)