from pydantic import BaseModel, ConfigDict, Field


class RecommendedJob(BaseModel):
    model_config = ConfigDict(extra="forbid")

    id: int
    title: str
    company: str
    location: str | None = None
    description: str | None = None
    required_skills: str | None = None
    experience_level: str | None = None
    employment_type: str | None = None
    salary_min: int | None = None
    salary_max: int | None = None
    job_url: str | None = None


class AgentResponse(BaseModel):
    model_config = ConfigDict(extra="forbid")

    assistant_message: str
    recommended_jobs: list[RecommendedJob] = Field(default_factory=list)
    career_guidance: list[str] = Field(default_factory=list)
    suggested_followups: list[str] = Field(default_factory=list)


class AgentChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=2000)
    user_id: int = Field(gt=0)
    thread_id: str | None = None


class AgentChatResponse(AgentResponse):
    thread_id: str
