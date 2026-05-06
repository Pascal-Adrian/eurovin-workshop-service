import uuid

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from auth.dependencies import require_approved_user
from auth.models import User
from db import get_async_db
from parts.models import Part
from parts.schemas import PartCreate, PartResponse, PartUpdate

PartsRouter = APIRouter(prefix="/parts", tags=["Parts"])


@PartsRouter.post("", response_model=PartResponse, status_code=status.HTTP_201_CREATED)
async def create_part(
    body: PartCreate,
    current_user: User = Depends(require_approved_user),
    db: AsyncSession = Depends(get_async_db),
):
    part = Part(user_id=current_user.id, **body.model_dump())
    db.add(part)
    await db.commit()
    await db.refresh(part)
    return part


@PartsRouter.get("", response_model=list[PartResponse])
async def list_parts(
    current_user: User = Depends(require_approved_user),
    db: AsyncSession = Depends(get_async_db),
):
    result = await db.execute(
        select(Part).where(Part.user_id == current_user.id)
    )
    return result.scalars().all()


@PartsRouter.get("/{part_id}", response_model=PartResponse)
async def get_part(
    part_id: uuid.UUID,
    current_user: User = Depends(require_approved_user),
    db: AsyncSession = Depends(get_async_db),
):
    result = await db.execute(
        select(Part).where(Part.id == part_id, Part.user_id == current_user.id)
    )
    part = result.scalar_one_or_none()
    if part is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Part not found")
    return part


@PartsRouter.put("/{part_id}", response_model=PartResponse)
async def update_part(
    part_id: uuid.UUID,
    body: PartUpdate,
    current_user: User = Depends(require_approved_user),
    db: AsyncSession = Depends(get_async_db),
):
    result = await db.execute(
        select(Part).where(Part.id == part_id, Part.user_id == current_user.id)
    )
    part = result.scalar_one_or_none()
    if part is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Part not found")

    for field, value in body.model_dump(exclude_unset=True).items():
        setattr(part, field, value)

    await db.commit()
    await db.refresh(part)
    return part


@PartsRouter.delete("/{part_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_part(
    part_id: uuid.UUID,
    current_user: User = Depends(require_approved_user),
    db: AsyncSession = Depends(get_async_db),
):
    result = await db.execute(
        select(Part).where(Part.id == part_id, Part.user_id == current_user.id)
    )
    part = result.scalar_one_or_none()
    if part is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Part not found")

    await db.delete(part)
    await db.commit()
