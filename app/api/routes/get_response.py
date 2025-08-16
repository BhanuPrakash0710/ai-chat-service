from fastapi import APIRouter
from app.services.llm_service import get_openai_response
from app.schemas import PromptRequest, PromptResponse

router = APIRouter(prefix="/get_response", tags=["get_response"])

@router.post("/", response_model=PromptResponse)
def prompt_endpoint(data: PromptRequest):
    output = get_openai_response(data.prompt)
    return PromptResponse(output=output)