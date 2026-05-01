from datetime import datetime, timezone
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from auth.dependencies import require_admin
from auth.models import User
from auth.schemas import UserReject, UserResponse
from db import get_async_db

AdminUsersRouter = APIRouter(prefix="/users", tags=["Admin - Users"])


class AdminUserResponse(UserResponse):
    email_verified_at: datetime | None
    approved_at: datetime | None
    rejected_at: datetime | None
    rejection_reason: str | None


async def _get_user_or_404(user_id: UUID, db: AsyncSession) -> User:
    result = await db.execute(
        select(User).where(User.id == user_id, User.deleted_at.is_(None))
    )
    user = result.scalar_one_or_none()
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="User not found"
        )
    return user


@AdminUsersRouter.get("", response_model=list[AdminUserResponse])
async def list_users(
    is_approved: bool | None = Query(None),
    page: int = Query(1, ge=1),
    limit: int = Query(20, ge=1, le=100),
    db: AsyncSession = Depends(get_async_db),
):
    query = (
        select(User)
        .where(User.deleted_at.is_(None))
        .order_by(User.created_at.desc())
        .offset((page - 1) * limit)
        .limit(limit)
    )
    if is_approved is not None:
        query = query.where(User.is_approved == is_approved)

    result = await db.execute(query)
    users = result.scalars().all()
    return [AdminUserResponse.model_validate(u) for u in users]


@AdminUsersRouter.post("/{user_id}/approve", response_model=AdminUserResponse)
async def approve_user(
    user_id: UUID,
    current_admin: User = Depends(require_admin),
    db: AsyncSession = Depends(get_async_db),
):
    user = await _get_user_or_404(user_id, db)

    if user.business_details is None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="User has not submitted business details",
        )

    if user.email_verified_at is None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="User has not verified their email",
        )

    if user.is_approved:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="User is already approved",
        )

    user.is_approved = True
    user.approved_at = datetime.now(timezone.utc)
    user.approved_by = current_admin.id
    await db.commit()
    await db.refresh(user)
    return AdminUserResponse.model_validate(user)


@AdminUsersRouter.post("/{user_id}/reject", response_model=AdminUserResponse)
async def reject_user(
    user_id: UUID,
    body: UserReject,
    current_admin: User = Depends(require_admin),
    db: AsyncSession = Depends(get_async_db),
):
    user = await _get_user_or_404(user_id, db)

    if user.rejected_at is not None and not user.is_approved:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="User is already rejected",
        )

    now = datetime.now(timezone.utc)
    user.is_approved = False
    user.rejected_at = now
    user.rejection_reason = body.reason
    user.rejected_by = current_admin.id

    await db.commit()
    await db.refresh(user)
    return AdminUserResponse.model_validate(user)
