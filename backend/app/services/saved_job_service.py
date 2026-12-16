
from sqlalchemy.orm import Session

from backend.app.models.user import User
from backend.app.models.job import Job
from backend.app.models.saved_jobs import SavedJob


def save_job(db: Session, user_id: int, job_id: int):
    user = db.get(User, user_id)
    if user is None:
        raise ValueError("User not found.")

    job = db.get(Job, job_id)
    if job is None:
        raise ValueError("Job not found.")

    existing = (
        db.query(SavedJob)
        .filter(
            SavedJob.user_id == user_id,
            SavedJob.job_id == job_id
        )
        .first()
    )

    if existing:
        return existing

    saved_job = SavedJob(
        user_id=user_id,
        job_id=job_id
    )

    db.add(saved_job)
    db.commit()
    db.refresh(saved_job)

    return saved_job


def get_saved_jobs(db: Session, user_id: int):
    user = db.get(User, user_id)
    if user is None:
        raise ValueError("User not found.")

    return (
        db.query(SavedJob)
        .filter(SavedJob.user_id == user_id)
        .order_by(SavedJob.saved_at.desc())
        .all()
    )


def remove_saved_job(db: Session, user_id: int, job_id: int):
    saved_job = (
        db.query(SavedJob)
        .filter(
            SavedJob.user_id == user_id,
            SavedJob.job_id == job_id
        )
        .first()
    )

    if saved_job is None:
        return False

    db.delete(saved_job)
    db.commit()

    return True
