from fastapi import APIRouter, HTTPException
from app.schemas.chat_schema import ChatRequest
from app.services.llm_service import generate_response
from app.utils.logger import logger

router = APIRouter()


@router.post("/chat")
def chat(request: ChatRequest):

    logger.info(
    f"user_id={request.user_id}, message={request.message}"
    )
    try:
        answer = generate_response(request.message)

        return {
            "success": True,
            "data": {
                "answer": answer,
                "intent": "general_chat",
                "sources": [],
                "tool_calls": [],
                "need_more_info": False
            }
        }

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Failed to generate response"
        )