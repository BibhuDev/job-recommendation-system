# CareerAI

CareerAI combines hybrid job search, a conversational career guide, saved jobs, and profile based recommendations. The interface follows the visual direction in `frontend/DESIGN.md` with cool paper surfaces, charcoal typography, and restrained mint accents.

## Run with Docker

Set `GROQ_API_KEY` (required for the career agent) and optionally `POSTGRES_PASSWORD`, then run:

```sh
docker compose up --build
```

The UI is at `http://localhost:5173`, the FastAPI docs are at `http://localhost:8000/docs`, and Postgres runs with pgvector on port 5432. Compose applies the Alembic migrations before starting the API.

## Run locally

Create a PostgreSQL database with pgvector enabled and configure `DATABASE_URL` and `GROQ_API_KEY` in the environment. Install backend packages and migrate:

```sh
python -m pip install -r requirements.txt
alembic upgrade head
uvicorn backend.app.main:app --reload
```

In another terminal:

```sh
cd frontend
npm install
npm run dev
```

Set `VITE_API_URL` if the API is not at `http://localhost:8000`. Create a user through `POST /users/register`, then enter its numeric ID under Your profile. Search uses BM25 and pgvector with reciprocal rank fusion followed by a cached Cross Encoder; the first reranked search downloads the model weights. If model loading is unavailable, hybrid search continues with RRF.

## Data and evaluation

Import the included CSV with `python -m backend.scripts.import_jobs` and generate vectors with `python -m backend.scripts.generate_embeddings`. The ingestion path hashes normalized job content and skips duplicate URLs or hashes. Search metrics for RRF and RRF plus Cross Encoder are available through `python -m backend.scripts.evaluate_search`.

All application schema changes are managed through Alembic. LangGraph checkpoint tables are initialized by the PostgreSQL checkpointer during API startup.
