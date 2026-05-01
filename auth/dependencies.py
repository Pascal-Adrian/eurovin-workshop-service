from joserfc import jwt
from joserfc.jwk import OctKey
from fastapi import Depends, HTTPException, Request, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from uuid6 import UUID

from db import get_async_db
from auth.models import User, UserRole
from redis_client import redis_client
from settings import get_settings

_settings = get_settings()
_jwt_key = OctKey.import_key(_settings.jwt_secret.get_secret_value().encode())


async def get_current_user(
    request: Request, db: AsyncSession = Depends(get_async_db)
) -> User:
    token = request.cookies.get("access_token")
    if not token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="Not authenticated"
        )
    try:
        token_obj = jwt.decode(token, _jwt_key)
        claims = token_obj.claims
    except Exception:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token"
        )
    if "purpose" in claims:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token"
        )
    jti = claims.get("jti")
    if jti and await redis_client.exists(f"token_blacklist:{jti}"):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token"
        )
    try:
        user_id = UUID(claims.get("sub", ""))
    except (ValueError, KeyError):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token"
        )
    result = await db.execute(
        select(User).where(User.id == user_id, User.deleted_at.is_(None))
    )
    user = result.scalar_one_or_none()
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="Not authenticated"
        )
    return user


async def require_verified_user(user: User = Depends(get_current_user)) -> User:
    if user.email_verified_at is None:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN, detail="Email not verified"
        )
    return user


async def require_approved_user(user: User = Depends(require_verified_user)) -> User:
    if not user.is_approved:
        if user.rejected_at is not None:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN, detail="Account rejected"
            )
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN, detail="Account pending approval"
        )
    return user


def require_roles(*roles: UserRole):
    async def dependency(user: User = Depends(require_approved_user)) -> User:
        if user.role not in roles:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN, detail="Insufficient permissions"
            )
        return user

    return dependency


require_admin = require_roles(UserRole.admin)
