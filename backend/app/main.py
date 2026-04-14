"""
FastAPI application entry point.

Responsibilities
----------------
- Initialise logging
- Configure CORS
- Mount rate limiter
- Register routers under /api/v1
- Register global exception handler
- Run DB init + stale-campaign recovery on startup
"""

from contextlib import asynccontextmanager
import logging

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
from sqlalchemy import text

from .config import settings
from .database import init_db, SessionLocal
from .models import Campaign, CampaignStatus
from .utils.logging import setup_logging, get_logger
from .routers import campaign, leads, whatsapp, health, regenerate, variations, campaigns

# ── Logging ───────────────────────────────────────────────────────────────
setup_logging(level=settings.LOG_LEVEL)
logger = get_logger(__name__)

# ── Rate Limiter ──────────────────────────────────────────────────────────
limiter = Limiter(key_func=get_remote_address)


# ── Lifespan (replaces deprecated on_event) ───────────────────────────────
@asynccontextmanager
async def lifespan(app: FastAPI):
    # ── Startup ──
    init_db()
    logger.info("Database initialised.")
    _recover_stale_campaigns()
    logger.info(
        "App started | env=%s | model=%s",
        settings.ENVIRONMENT,
        settings.OLLAMA_MODEL,
    )
    yield
    # ── Shutdown ──
    logger.info("App shutting down.")


def _recover_stale_campaigns() -> None:
    """
    If the server was restarted while a campaign was mid-pipeline,
    its status would be stuck on 'running' forever.  Mark these as failed
    so the frontend can surface the error instead of polling indefinitely.
    """
    db = SessionLocal()
    try:
        stale = (
            db.query(Campaign)
            .filter(Campaign.status == CampaignStatus.running)
            .all()
        )
        if stale:
            logger.warning(
                "Recovering %d stale campaign(s) → marking as failed.", len(stale)
            )
            for c in stale:
                c.status = CampaignStatus.failed
            db.commit()
    except Exception as exc:
        logger.error("Stale-campaign recovery failed: %s", exc)
    finally:
        db.close()


# ── App ───────────────────────────────────────────────────────────────────
app = FastAPI(
    title="AI Marketing Employee",
    description="Production-grade AI marketing automation API",
    version="1.1.0",
    docs_url="/docs",
    redoc_url="/redoc",
    lifespan=lifespan,
)

# Attach rate limiter
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ── Global exception handler ──────────────────────────────────────────────
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception) -> JSONResponse:
    logger.error(
        "Unhandled exception | path=%s | error=%s",
        request.url.path,
        str(exc),
        exc_info=True,
    )
    status = 500
    message = "An internal server error occurred."

    # Preserve HTTP exceptions
    if hasattr(exc, "status_code"):
        status = exc.status_code
        message = getattr(exc, "detail", str(exc))

    return JSONResponse(
        status_code=status,
        content={
            "error": True,
            "message": message,
            "type": type(exc).__name__,
            "path": str(request.url.path),
        },
    )


# ── Routers (all under /api/v1) ───────────────────────────────────────────
_PREFIX = "/api/v1"

app.include_router(campaign.router,    prefix=_PREFIX)
app.include_router(campaigns.router,   prefix=_PREFIX)
app.include_router(leads.router,       prefix=_PREFIX)
app.include_router(whatsapp.router,    prefix=_PREFIX)
app.include_router(health.router)                      # /health — no versioning
app.include_router(regenerate.router,  prefix=_PREFIX)
app.include_router(variations.router,  prefix=_PREFIX)


@app.get("/")
async def root():
    return {
        "service": "AI Marketing Employee API",
        "version": "1.1.0",
        "docs": "/docs",
        "health": "/health",
    }
