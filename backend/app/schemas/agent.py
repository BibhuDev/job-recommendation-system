from typing import Optional

from pydantic import BaseModel, Field


class AgentChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=2000)
    user_id: int = Field(gt=0)
    thread_id: Optional[str] = None


class AgentChatResponse(BaseModel):
    response: str
    thread_id: str