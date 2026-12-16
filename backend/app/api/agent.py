from uuid import uuid4

from fastapi import APIRouter, HTTPException
from langchain_core.messages import HumanMessage

from backend.app.agents.graph import agent
from backend.app.schemas.agent import (
    AgentChatRequest,
    AgentChatResponse
)

from fastapi import Depends
from sqlalchemy.orm import Session

from backend.app.db.database import get_db
from backend.app.services.recommendation_service import (
    recommend_jobs_for_user
)

router = APIRouter(
    prefix="/agent",
    tags=["AI Agent"]
)


@router.post("/chat", response_model=AgentChatResponse)
def chat_with_agent(request: AgentChatRequest):
    thread_id = request.thread_id or str(uuid4())

    config = {
        "configurable": {
            "thread_id": thread_id
        }
    }

    try:
        result = agent.invoke(
            {
                "messages": [
                    HumanMessage(content=request.message)
                ]
            },
            config=config
        )

        response_message = result["messages"][-1]

        return AgentChatResponse(
            response=response_message.content,
            thread_id=thread_id
        )

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Agent execution failed. Check the backend logs."
        )

@router.get("/recommendations/{user_id}")
def get_personalized_recommendations(
    user_id: int,
    db: Session = Depends(get_db)
):
    try:
        jobs = recommend_jobs_for_user(
            db=db,
            user_id=user_id,
            limit=5
        )

        return {
            "user_id": user_id,
            "count": len(jobs),
            "recommendations": [
                {
                    "id": job.id,
                    "title": job.title,
                    "company": job.company,
                    "location": job.location,
                    "required_skills": job.required_skills,
                    "experience_level": job.experience_level,
                    "employment_type": job.employment_type,
                    "salary_min": job.salary_min,
                    "salary_max": job.salary_max,
                    "job_url": job.job_url
                }
                for job in jobs
            ]
        }

    except ValueError as error:
        raise HTTPException(
            status_code=404 if str(error) == "User not found." else 400,
            detail=str(error)
        )

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Could not generate job recommendations."
        )