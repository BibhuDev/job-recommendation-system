import re
from functools import lru_cache

from rank_bm25 import BM25Okapi
from sqlalchemy.orm import Session

from backend.app.models.job import Job
from backend.app.services.embedding_service import generate_query_embedding


def tokenize(text: str) -> list[str]:
    return re.findall(r"\b\w+\b", text.lower())


def _filtered_query(db: Session, skills=None, location=None,
                    employment_type=None, experience_level=None):
    query = db.query(Job).filter(Job.is_active.is_(True))
    if skills:
        values = skills if isinstance(skills, (list, tuple)) else [skills]
        query = query.filter(*[Job.required_skills.ilike(f"%{v}%") for v in values])
    if location:
        query = query.filter(Job.location.ilike(f"%{location}%"))
    if employment_type:
        query = query.filter(Job.employment_type.ilike(f"%{employment_type}%"))
    if experience_level:
        query = query.filter(Job.experience_level.ilike(f"%{experience_level}%"))
    return query


def bm25_search(db: Session, query: str, skip: int = 0, limit: int = 20,
                skills=None, location=None, employment_type=None,
                experience_level=None):
    jobs = _filtered_query(db, skills, location, employment_type, experience_level).all()
    if not jobs:
        return []
    documents = [tokenize(" ".join([job.title or "", job.company or "", job.location or "",
        job.description or "", job.required_skills or "", job.experience_level or "",
        job.employment_type or ""])) for job in jobs]
    query_tokens = tokenize(query)
    if not query_tokens:
        return []
    ranked = sorted(zip(jobs, BM25Okapi(documents).get_scores(query_tokens)),
                    key=lambda item: item[1], reverse=True)
    return [job for job, score in ranked if score > 0][skip:skip + limit]


def semantic_search(db: Session, query: str, skip: int = 0, limit: int = 20,
                    skills=None, location=None, employment_type=None,
                    experience_level=None):
    embedding = generate_query_embedding(query)
    return (_filtered_query(db, skills, location, employment_type, experience_level)
        .filter(Job.embedding.is_not(None))
        .order_by(Job.embedding.cosine_distance(embedding))
        .offset(skip).limit(limit).all())


@lru_cache(maxsize=1)
def get_cross_encoder():
    from sentence_transformers import CrossEncoder
    return CrossEncoder("cross-encoder/ms-marco-MiniLM-L-6-v2")


def rrf_search(db: Session, query: str, limit: int = 30, skills=None,
               location=None, employment_type=None, experience_level=None):
    filters = dict(skills=skills, location=location, employment_type=employment_type,
                   experience_level=experience_level)
    bm25 = bm25_search(db, query, limit=100, **filters)
    semantic = semantic_search(db, query, limit=100, **filters)
    scores, jobs = {}, {}
    for results in (bm25, semantic):
        for rank, job in enumerate(results, 1):
            scores[job.id] = scores.get(job.id, 0) + 1 / (60 + rank)
            jobs[job.id] = job
    return sorted(jobs.values(), key=lambda job: scores[job.id], reverse=True)[:limit]


def rerank_candidates(query: str, candidates: list[Job]):
    if not candidates:
        return []
    model = get_cross_encoder()
    pairs = [(query, " ".join(filter(None, [job.title, job.company, job.location,
        job.description, job.required_skills, job.experience_level, job.employment_type])))
        for job in candidates[:30]]
    scores = model.predict(pairs)
    return [job for _, job in sorted(zip(scores, candidates[:30]),
                                     key=lambda item: float(item[0]), reverse=True)]


def hybrid_search(db: Session, query: str, skip: int = 0, limit: int = 20,
                  skills=None, location=None, employment_type=None,
                  experience_level=None, rerank: bool = True):
    candidates = rrf_search(db, query, limit=max(30, limit + skip), skills=skills,
        location=location, employment_type=employment_type,
        experience_level=experience_level)
    if rerank:
        try:
            candidates = rerank_candidates(query, candidates[:30]) + candidates[30:]
        except Exception:
            # Keep search available when model weights are unavailable.
            pass
    return candidates[skip:skip + limit]
