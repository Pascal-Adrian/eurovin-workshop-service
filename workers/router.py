import uuid

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from auth.dependencies import require_approved_user
from auth.models import User
from db import get_async_db
from stations.models import Station
from workers.models import Worker
from workers.schemas import WorkerCreate, WorkerResponse, WorkerUpdate

WorkersRouter = APIRouter(prefix="/workers", tags=["Workers"])


@WorkersRouter.post("", response_model=WorkerResponse, status_code=status.HTTP_201_CREATED)
async def create_worker(
    body: WorkerCreate,
    current_user: User = Depends(require_approved_user),
    db: AsyncSession = Depends(get_async_db),
):
    if body.station_id is not None:
        result = await db.execute(
            select(Station).where(Station.id == body.station_id, Station.user_id == current_user.id)
        )
        if result.scalar_one_or_none() is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Station not found")

    worker = Worker(user_id=current_user.id, **body.model_dump())
    db.add(worker)
    await db.commit()
    await db.refresh(worker)
    return worker


@WorkersRouter.get("", response_model=list[WorkerResponse])
async def list_workers(
    current_user: User = Depends(require_approved_user),
    db: AsyncSession = Depends(get_async_db),
):
    result = await db.execute(
        select(Worker).where(Worker.user_id == current_user.id)
    )
    return result.scalars().all()


@WorkersRouter.get("/{worker_id}", response_model=WorkerResponse)
async def get_worker(
    worker_id: uuid.UUID,
    current_user: User = Depends(require_approved_user),
    db: AsyncSession = Depends(get_async_db),
):
    result = await db.execute(
        select(Worker).where(Worker.id == worker_id, Worker.user_id == current_user.id)
    )
    worker = result.scalar_one_or_none()
    if worker is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Worker not found")
    return worker


@WorkersRouter.put("/{worker_id}", response_model=WorkerResponse)
async def update_worker(
    worker_id: uuid.UUID,
    body: WorkerUpdate,
    current_user: User = Depends(require_approved_user),
    db: AsyncSession = Depends(get_async_db),
):
    result = await db.execute(
        select(Worker).where(Worker.id == worker_id, Worker.user_id == current_user.id)
    )
    worker = result.scalar_one_or_none()
    if worker is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Worker not found")

    data = body.model_dump(exclude_unset=True)

    if "station_id" in data and data["station_id"] is not None:
        station_result = await db.execute(
            select(Station).where(Station.id == data["station_id"], Station.user_id == current_user.id)
        )
        if station_result.scalar_one_or_none() is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Station not found")

    for field, value in data.items():
        setattr(worker, field, value)

    await db.commit()
    await db.refresh(worker)
    return worker


@WorkersRouter.delete("/{worker_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_worker(
    worker_id: uuid.UUID,
    current_user: User = Depends(require_approved_user),
    db: AsyncSession = Depends(get_async_db),
):
    result = await db.execute(
        select(Worker).where(Worker.id == worker_id, Worker.user_id == current_user.id)
    )
    worker = result.scalar_one_or_none()
    if worker is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Worker not found")

    await db.delete(worker)
    await db.commit()