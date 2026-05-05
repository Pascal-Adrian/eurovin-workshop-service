import uuid

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from auth.dependencies import require_approved_user
from auth.models import User
from db import get_async_db
from stations.models import Station
from stations.schemas import StationCreate, StationResponse, StationUpdate

StationsRouter = APIRouter(prefix="/stations", tags=["Stations"])


@StationsRouter.post("", response_model=StationResponse, status_code=status.HTTP_201_CREATED)
async def create_station(
    body: StationCreate,
    current_user: User = Depends(require_approved_user),
    db: AsyncSession = Depends(get_async_db),
):
    station = Station(user_id=current_user.id, **body.model_dump())
    db.add(station)
    await db.commit()
    await db.refresh(station)
    return station


@StationsRouter.get("", response_model=list[StationResponse])
async def list_stations(
    current_user: User = Depends(require_approved_user),
    db: AsyncSession = Depends(get_async_db),
):
    result = await db.execute(
        select(Station).where(Station.user_id == current_user.id)
    )
    return result.scalars().all()


@StationsRouter.get("/{station_id}", response_model=StationResponse)
async def get_station(
    station_id: uuid.UUID,
    current_user: User = Depends(require_approved_user),
    db: AsyncSession = Depends(get_async_db),
):
    result = await db.execute(
        select(Station).where(Station.id == station_id, Station.user_id == current_user.id)
    )
    station = result.scalar_one_or_none()
    if station is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Station not found")
    return station


@StationsRouter.put("/{station_id}", response_model=StationResponse)
async def update_station(
    station_id: uuid.UUID,
    body: StationUpdate,
    current_user: User = Depends(require_approved_user),
    db: AsyncSession = Depends(get_async_db),
):
    result = await db.execute(
        select(Station).where(Station.id == station_id, Station.user_id == current_user.id)
    )
    station = result.scalar_one_or_none()
    if station is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Station not found")

    for field, value in body.model_dump(exclude_unset=True).items():
        setattr(station, field, value)

    await db.commit()
    await db.refresh(station)
    return station


@StationsRouter.delete("/{station_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_station(
    station_id: uuid.UUID,
    current_user: User = Depends(require_approved_user),
    db: AsyncSession = Depends(get_async_db),
):
    result = await db.execute(
        select(Station).where(Station.id == station_id, Station.user_id == current_user.id)
    )
    station = result.scalar_one_or_none()
    if station is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Station not found")

    await db.delete(station)
    await db.commit()