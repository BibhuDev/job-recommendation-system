
from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from sqlalchemy import text

from backend.app.core.config import settings
from backend.app.db.database import get_db

from backend.app.api import users, profiles, preferences, jobs

from backend.app.api.agent import router as agent_router

from backend.app.api.saved_job import router as saved_jobs_router
from backend.app.api.interactions import router as interactions_router
from backend.app.agents.graph import setup_checkpointer

app = FastAPI(
    title=settings.PROJECT_NAME,
    description="AI-Powered Job Search and Recommendation Agent",
    version=settings.PROJECT_VERSION,
    debug=settings.DEBUG
)
app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"], allow_credentials=True, allow_methods=["*"], allow_headers=["*"])


app.include_router(users.router)
app.include_router(profiles.router)
app.include_router(preferences.router)
app.include_router(jobs.router)
app.include_router(agent_router)
app.include_router(saved_jobs_router)
app.include_router(interactions_router)


@app.on_event("startup")
def initialize_checkpoint_tables():
    setup_checkpointer()

@app.get("/")
def home():
    return {
        "message": "Welcome to CareerAI!",
        "status": "API is running"
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.get("/db-health")
def database_health(db: Session = Depends(get_db)):
    db.execute(text("SELECT 1"))
    return {"database": "connected", "status": "healthy"}
