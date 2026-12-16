"""Add normalized job hashes and interaction history."""
import hashlib
import re

from alembic import op
import sqlalchemy as sa

revision = "c6f401d9a2b1"
down_revision = "767798872891"
branch_labels = None
depends_on = None


def _digest(row):
    fields = [row["title"], row["company"], row["location"], row["description"],
              row["required_skills"], row["experience_level"], row["employment_type"]]
    normalized = "\x1f".join(
        re.sub(r"\s+", " ", " ".join((value or "").lower().split())).strip()
        for value in fields
    )
    return hashlib.sha256(normalized.encode("utf-8")).hexdigest()


def upgrade():
    op.add_column("jobs", sa.Column("content_hash", sa.String(length=64), nullable=True))
    connection = op.get_bind()
    jobs = sa.table("jobs", sa.column("id", sa.Integer), sa.column("title", sa.String),
        sa.column("company", sa.String), sa.column("location", sa.String),
        sa.column("description", sa.Text), sa.column("required_skills", sa.Text),
        sa.column("experience_level", sa.String), sa.column("employment_type", sa.String),
        sa.column("content_hash", sa.String))
    rows = connection.execute(sa.select(jobs)).mappings()
    used = set()
    for row in rows:
        digest = _digest(row)
        # Legacy duplicate rows remain intact; only the first gets the unique hash.
        if digest in used:
            continue
        used.add(digest)
        connection.execute(jobs.update().where(jobs.c.id == row["id"]).values(content_hash=digest))
    op.create_index("ix_jobs_content_hash", "jobs", ["content_hash"], unique=True)
    op.create_table("job_interactions",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("user_id", sa.Integer(), sa.ForeignKey("users.id", ondelete="CASCADE"), nullable=False),
        sa.Column("job_id", sa.Integer(), sa.ForeignKey("jobs.id", ondelete="CASCADE"), nullable=False),
        sa.Column("interaction_type", sa.String(length=16), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False))
    op.create_index("ix_job_interactions_user_id", "job_interactions", ["user_id"])
    op.create_index("ix_job_interactions_job_id", "job_interactions", ["job_id"])
    op.create_index("ix_job_interactions_interaction_type", "job_interactions", ["interaction_type"])


def downgrade():
    op.drop_index("ix_job_interactions_interaction_type", table_name="job_interactions")
    op.drop_index("ix_job_interactions_job_id", table_name="job_interactions")
    op.drop_index("ix_job_interactions_user_id", table_name="job_interactions")
    op.drop_table("job_interactions")
    op.drop_index("ix_jobs_content_hash", table_name="jobs")
    op.drop_column("jobs", "content_hash")
