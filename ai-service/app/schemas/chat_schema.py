from pydantic import BaseModel


class ChatRequest(BaseModel):
    user_id: str
    session_id: str
    message: str


class ChatData(BaseModel):
    answer: str
    intent: str
    sources: list
    tool_calls: list
    need_more_info: bool


class ChatResponse(BaseModel):
    success: bool
    data: ChatData