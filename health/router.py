from fastapi import APIRouter, Depends
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from db import get_db, get_async_db
from health.schemas import HealthResponse
from redis_client import redis_client

HealthRouter = APIRouter(prefix="/health", tags=["Health"])


@HealthRouter.get(path="", response_model=HealthResponse)
async def health_check(
    db=Depends(get_db), async_db: AsyncSession = Depends(get_async_db)
):
    try:
        result = db.execute(text("SELECT 1"))
        sync_ok = result.scalar() == 1
    except Exception:
        sync_ok = False

    try:
        result = await async_db.execute(text("SELECT 1"))
        async_ok = result.scalar() == 1
    except Exception:
        async_ok = False

    try:
        redis_ok = await redis_client.ping()
    except Exception:
        redis_ok = False

    return {
        "sync_connection": "ok" if sync_ok else "failed",
        "async_connection": "ok" if async_ok else "failed",
        "redis_connection": "ok" if redis_ok else "failed",
    }
