import uuid

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import selectinload
from sqlalchemy.ext.asyncio import AsyncSession

from auth.dependencies import require_approved_user
from auth.models import User
from cars.models import Car
from cars.schemas import CarCreate, CarResponse, CarUpdate
from clients.models import Client
from db import get_async_db

CarsRouter = APIRouter(prefix="/cars", tags=["Cars"])


@CarsRouter.post("", response_model=CarResponse, status_code=status.HTTP_201_CREATED)
async def create_car(
    body: CarCreate,
    current_user: User = Depends(require_approved_user),
    db: AsyncSession = Depends(get_async_db),
):
    if body.owner_id is not None:
        result = await db.execute(
            select(Client).where(Client.id == body.owner_id, Client.user_id == current_user.id)
        )
        if result.scalar_one_or_none() is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Owner not found")

    car = Car(user_id=current_user.id, **body.model_dump())
    db.add(car)
    await db.commit()
    await db.refresh(car)
    return car


@CarsRouter.get("", response_model=list[CarResponse])
async def list_cars(
    current_user: User = Depends(require_approved_user),
    db: AsyncSession = Depends(get_async_db),
):
    result = await db.execute(
        select(Car).where(Car.user_id == current_user.id).options(selectinload(Car.owner))
    )
    return result.scalars().all()


@CarsRouter.get("/{car_id}", response_model=CarResponse)
async def get_car(
    car_id: uuid.UUID,
    current_user: User = Depends(require_approved_user),
    db: AsyncSession = Depends(get_async_db),
):
    result = await db.execute(
        select(Car).where(Car.id == car_id, Car.user_id == current_user.id).options(selectinload(Car.owner))
    )
    car = result.scalar_one_or_none()
    if car is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Car not found")
    return car


@CarsRouter.put("/{car_id}", response_model=CarResponse)
async def update_car(
    car_id: uuid.UUID,
    body: CarUpdate,
    current_user: User = Depends(require_approved_user),
    db: AsyncSession = Depends(get_async_db),
):
    result = await db.execute(
        select(Car).where(Car.id == car_id, Car.user_id == current_user.id)
    )
    car = result.scalar_one_or_none()
    if car is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Car not found")

    data = body.model_dump(exclude_unset=True)

    if "owner_id" in data and data["owner_id"] is not None:
        owner_result = await db.execute(
            select(Client).where(Client.id == data["owner_id"], Client.user_id == current_user.id)
        )
        if owner_result.scalar_one_or_none() is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Owner not found")

    for field, value in data.items():
        setattr(car, field, value)

    await db.commit()

    result = await db.execute(
        select(Car).where(Car.id == car_id).options(selectinload(Car.owner))
    )
    return result.scalar_one()


@CarsRouter.delete("/{car_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_car(
    car_id: uuid.UUID,
    current_user: User = Depends(require_approved_user),
    db: AsyncSession = Depends(get_async_db),
):
    result = await db.execute(
        select(Car).where(Car.id == car_id, Car.user_id == current_user.id)
    )
    car = result.scalar_one_or_none()
    if car is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Car not found")

    await db.delete(car)
    await db.commit()
