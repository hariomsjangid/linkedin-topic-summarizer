from fastapi import FastAPI
from app.api.routes import router
from app.core.config import settings
from app.core.logging import configure_logging
from app.core.middleware import CorrelationIdMiddleware
from app.db.session import init_db

configure_logging()

app = FastAPI(
    title=settings.app_name,
    version="1.0.0",
    description="Enterprise LinkedIn topic feed summarizer API",
)

app.add_middleware(CorrelationIdMiddleware)
app.include_router(router)

@app.on_event("startup")
def on_startup() -> None:
    init_db()

@app.get("/health", tags=["health"])
def health() -> dict[str, str]:
    return {"status": "ok", "service": settings.app_name, "env": settings.app_env}
