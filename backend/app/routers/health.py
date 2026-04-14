"""Health check router — verifies API, DB, and LLM connectivity."""

import logging

from fastapi import APIRouter, Depends
from sqlalchemy import text
from sqlalchemy.orm import Session

from ..database import get_db
from ..services.llm_service import llm_service
from ..config import settings

logger = logging.getLogger(__name__)

router = APIRouter(tags=["health"])


from pydantic import BaseModel

class LogPayload(BaseModel):
    error: str
    info: str

@router.post("/log_error")
async def log_client_error(payload: LogPayload):
    logger.critical(f"React Error: {payload.error}\nInfo: {payload.info}")
    return {"status": "logged"}


@router.get("/health")
async def health_check(db: Session = Depends(get_db)):
    """
    Comprehensive health check.

    Checks
    ------
    - Database connectivity
    - LLM service reachability (non-blocking quick probe)

    Returns 200 even when LLM is degraded so load-balancers don't
    cycle the pod — the ``llm`` field tells you the real status.
    """
    # ── Database ──────────────────────────────────────────────────────────
    try:
        db.execute(text("SELECT 1"))
        db_status = "connected"
    except Exception as exc:
        logger.error("DB health check failed: %s", exc)
        db_status = f"error: {exc}"

    # ── LLM ───────────────────────────────────────────────────────────────
    llm_status = await llm_service.health_check()

    return {
        "status": "ok",
        "version": "1.1.0",
        "environment": settings.ENVIRONMENT,
        "database": db_status,
        "llm": llm_status,
    }
