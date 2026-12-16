
from sqlalchemy.orm import Session

from backend.app.models.user import User
from backend.app.models.job import Job
from backend.app.services.search_service import hybrid_search


def _normalize(value: str) -> str:
    return " ".join(value.lower().strip().split())


def _matches_location(job: Job, preferred_locations: str) -> bool:
    if not job.location:
        return False

    locations = [
        _normalize(item)
        for item in preferred_locations.replace(";", ",").split(",")
        if item.strip()
    ]

    job_location = _normalize(job.location)

    # A job is eligible if it matches at least one preferred location.
    return any(
        location in job_location or job_location in location
        for location in locations
    )


def _matches_employment_type(job: Job, preferred_type: str) -> bool:
    if not job.employment_type:
        return False

    job_type = _normalize(job.employment_type)
    wanted_type = _normalize(preferred_type)

    aliases = {
        "intern": "internship",
        "internship": "internship",
        "full time": "full-time",
        "full-time": "full-time",
        "part time": "part-time",
        "part-time": "part-time",
        "contract": "contract",
        "freelance": "freelance",
    }

    return aliases.get(job_type, job_type) == aliases.get(
        wanted_type, wanted_type
    )


def recommend_jobs_for_user(
    db: Session,
    user_id: int,
    limit: int = 5
):
    user = db.get(User, user_id)

    if user is None:
        raise ValueError("User not found.")

    profile = user.profile
    preferences = user.preferences

    if profile is None and preferences is None:
        raise ValueError("User has no profile or job preferences yet.")

    search_parts = []

    if profile:
        if profile.headline:
            search_parts.append(profile.headline)

        if profile.skills:
            search_parts.append(f"Skills: {profile.skills}")

        if profile.experience_years is not None:
            search_parts.append(
                f"Experience: {profile.experience_years} years"
            )

        if profile.bio:
            search_parts.append(profile.bio)

    if preferences:
        if preferences.preferred_roles:
            search_parts.append(
                f"Preferred roles: {preferences.preferred_roles}"
            )

    query = " ".join(search_parts).strip()

    if not query:
        raise ValueError(
            "Your profile does not contain enough information "
            "to generate recommendations."
        )

    # Retrieve a larger candidate set before applying hard filters.
    candidates = hybrid_search(
        db=db,
        query=query,
        skip=0,
        limit=100
    )

    # Apply only explicit preferences that the current Job schema supports.
    filtered_jobs = candidates

    if preferences:
        if preferences.preferred_locations:
            filtered_jobs = [
                job for job in filtered_jobs
                if _matches_location(
                    job,
                    preferences.preferred_locations
                )
            ]

        if preferences.employment_type:
            filtered_jobs = [
                job for job in filtered_jobs
                if _matches_employment_type(
                    job,
                    preferences.employment_type
                )
            ]

    return filtered_jobs[:limit]
