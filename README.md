# LinkedIn Topic Feed Summarizer

Enterprise-grade starter application to ingest user-submitted LinkedIn post text/URLs, classify posts by topic tags, generate summaries and insights, and expose topic-wise feeds and digests.

> Important: This project is designed for official API integrations and user-submitted content. Do not scrape LinkedIn or automate LinkedIn pages without legal/API approval.

## Features

- FastAPI backend with OpenAPI docs
- Clean architecture style: API, service, repository, domain, infra
- PostgreSQL + SQLAlchemy models
- Redis-ready rate limiting/cache abstraction
- LLM provider abstraction with mock and OpenAI-compatible implementation
- Topic classification and insights generation
- Summary, key points, action items, sentiment, and professional relevance score
- API key authentication
- Correlation ID middleware
- Structured JSON logging
- Docker Compose for local PostgreSQL + Redis + API
- Pytest unit tests
- Production-ready config via environment variables

## Architecture

```mermaid
flowchart LR
    UI[Next.js / Web UI] --> API[FastAPI API Gateway]
    API --> AUTH[API Key Auth]
    API --> POST[Post Service]
    POST --> TAG[Topic Tagging Service]
    POST --> SUM[Summarization Service]
    SUM --> LLM[LLM Provider]
    POST --> DB[(PostgreSQL)]
    API --> REDIS[(Redis Cache)]
    API --> OBS[Logs / Metrics / Traces]
```

## Quick Start

```bash
cp .env.example .env

docker compose up --build
```

Open:

- API docs: http://localhost:8000/docs
- Health: http://localhost:8000/health

Use header:

```text
X-API-Key: local-dev-key
```

## Run Tests

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
pytest -q
```

## Sample Request

```bash
curl -X POST http://localhost:8000/v1/posts/submit \
  -H 'Content-Type: application/json' \
  -H 'X-API-Key: local-dev-key' \
  -d '{
    "source_url": "https://www.linkedin.com/posts/sample",
    "author_name": "Sample Author",
    "content": "AI agents are changing how engineering teams build internal tools...",
    "requested_tags": ["AI", "Engineering"]
  }'
```

## Roadmap

1. Manual post input MVP
2. OAuth + official LinkedIn API integration where approved
3. Daily/weekly digest scheduler
4. Vector search with pgvector
5. Frontend dashboard
6. Multi-tenant organizations and RBAC
7. Cost governance and LLM token budgets
8. Human feedback loop for summary quality
