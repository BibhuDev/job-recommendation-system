import json

from langchain_core.tools import tool
from pydantic import BaseModel, Field

from backend.app.db.database import SessionLocal
from backend.app.services.search_service import hybrid_search

from typing import Annotated

from langchain_core.tools import InjectedToolArg
from langgraph.prebuilt import InjectedState

from backend.app.services.saved_job_service import save_job
from backend.app.db.database import SessionLocal

class JobSearchInput(BaseModel):
    query: str = Field(
        description="The job title, skills, technologies, or role the user is looking for."
    )
    skills: list[str] | None = None
    location: str | None = None
    employment_type: str | None = None
    experience_level: str | None = None


@tool(args_schema=JobSearchInput)
def search_jobs(query: str, skills: list[str] | None = None,
                location: str | None = None, employment_type: str | None = None,
                experience_level: str | None = None) -> str:
    """Search the job database using hybrid keyword and semantic search."""

    db = SessionLocal()

    try:
        jobs = hybrid_search(
            db=db,
            query=query,
            skip=0,
            limit=5,
            skills=skills, location=location,
            employment_type=employment_type, experience_level=experience_level
        )

        results = []

        for job in jobs:
            results.append({
                "id": job.id,
                "title": job.title,
                "company": job.company,
                "location": job.location,
                "description": (job.description or "")[:500],
                "required_skills": job.required_skills,
                "experience_level": job.experience_level,
                "employment_type": job.employment_type,
                "salary_min": job.salary_min,
                "salary_max": job.salary_max,
                "job_url": job.job_url
            })

        if not results:
            return "No matching jobs were found."

        return json.dumps(results, ensure_ascii=False)

    except Exception as error:
        return f"Job search failed: {str(error)}"

    finally:
        db.close()


@tool
def save_job_tool(
    job_id: int,
    user_id: Annotated[int, InjectedState("user_id")]
) -> str:
    """Save a job from the job database to the current user's saved jobs."""

    db = SessionLocal()

    try:
        saved = save_job(
            db=db,
            user_id=user_id,
            job_id=job_id
        )

        return (
            f"Job {job_id} saved successfully for user {user_id}. "
            f"Saved job record ID: {saved.id}."
        )

    except ValueError as error:
        return str(error)

    except Exception:
        return "Unable to save this job due to a database error."

    finally:
        db.close()

tools = [search_jobs, save_job_tool]
