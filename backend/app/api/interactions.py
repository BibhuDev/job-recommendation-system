from datetime import datetime
from typing import Literal

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session

from backend.app.db.database import get_db
from backend.app.models.interaction import JobInteraction
from backend.app.models.job import Job
from backend.app.models.user import User

router = APIRouter(prefix="/interactions", tags=["Interactions"])


class InteractionCreate(BaseModel):
    user_id: int
    job_id: int
    interaction_type: Literal["view", "click", "save", "dismiss"]


@router.post("")
def create_interaction(data: InteractionCreate, db: Session = Depends(get_db)):
    if db.get(User, data.user_id) is None or db.get(Job, data.job_id) is None:
        raise HTTPException(status_code=404, detail="User or job not found")
    record = JobInteraction(**data.model_dump())
    db.add(record)
    db.commit()
    db.refresh(record)
    return {"id": record.id, "user_id": record.user_id, "job_id": record.job_id,
            "interaction_type": record.interaction_type, "created_at": record.created_at}
