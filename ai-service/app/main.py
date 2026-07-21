from fastapi import FastAPI

from app.routes.health import router as health_router
from app.routes.chat import router as chat_router
from app.routes.embed import router as embed_router

app = FastAPI()

app.include_router(
    health_router,
    prefix="/api/v1"
)

app.include_router(
    chat_router,
    prefix="/api/v1"
)

app.include_router(
    embed_router,
    prefix="/api/v1"
)