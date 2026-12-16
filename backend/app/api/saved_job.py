
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.app.db.database import get_db
from backend.app.services.saved_job_service import (
    save_job,
    get_saved_jobs,
    remove_saved_job
)

router = APIRouter(
    prefix="/users",
    tags=["Saved Jobs"]
)


@router.post("/{user_id}/saved-jobs/{job_id}")
def save_job_endpoint(
    user_id: int,
    job_id: int,
    db: Session = Depends(get_db)
):
    try:
        saved = save_job(db, user_id, job_id)

        return {
            "message": "Job saved successfully.",
            "saved_job_id": saved.id,
            "user_id": saved.user_id,
            "job_id": saved.job_id
        }

    except ValueError as error:
        raise HTTPException(status_code=404, detail=str(error))


@router.get("/{user_id}/saved-jobs")
def get_saved_jobs_endpoint(
    user_id: int,
    db: Session = Depends(get_db)
):
    try:
        saved_jobs = get_saved_jobs(db, user_id)

        return {
            "user_id": user_id,
            "count": len(saved_jobs),
            "saved_jobs": [
                {
                    "id": saved.id,
                    "job_id": saved.job_id,
                    "saved_at": saved.saved_at
                }
                for saved in saved_jobs
            ]
        }

    except ValueError as error:
        raise HTTPException(status_code=404, detail=str(error))


@router.delete("/{user_id}/saved-jobs/{job_id}")
def remove_saved_job_endpoint(
    user_id: int,
    job_id: int,
    db: Session = Depends(get_db)
):
    removed = remove_saved_job(db, user_id, job_id)

    if not removed:
        raise HTTPException(
            status_code=404,
            detail="Saved job not found."
        )

    return {"message": "Job removed from saved jobs."}
