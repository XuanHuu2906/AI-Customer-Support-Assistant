from fastapi import APIRouter
from app.schemas.embed_schema import EmbedRequest

router = APIRouter()


@router.post("/embed")
def embed(request: EmbedRequest):

    return {
        "success": True,
        "data": {
            "text_length": len(request.text)
        }
    }