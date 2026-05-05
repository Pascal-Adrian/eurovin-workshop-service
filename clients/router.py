import uuid

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import delete, func, select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from auth.dependencies import require_approved_user
from auth.models import User
from cars.models import Car
from cars.schemas import CarResponse
from clients.models import Client
from clients.schemas import ClientCreate, ClientResponse, ClientUpdate
from db import get_async_db
from service_records.models import ServiceRecord, ServiceRecordPart

ClientsRouter = APIRouter(prefix="/clients", tags=["Clients"])


def _build_client_select(user_id: uuid.UUID, client_id: uuid.UUID | None = None):
    cars_count = (
        select(func.count(Car.id))
        .where(Car.owner_id == Client.id)
        .correlate(Client)
        .scalar_subquery()
    )
    records_count = (
        select(func.count(ServiceRecord.id))
        .join(Car, ServiceRecord.car_id == Car.id)
        .where(Car.owner_id == Client.id)
        .correlate(Client)
        .scalar_subquery()
    )
    stmt = select(Client, cars_count.label("cars_count"), records_count.label("service_records_count")).where(
        Client.user_id == user_id
    )
    if client_id is not None:
        stmt = stmt.where(Client.id == client_id)
    return stmt


def _row_to_response(row) -> ClientResponse:
    client, cars_count, service_records_count = row
    return ClientResponse(
        id=client.id,
        full_name=client.full_name,
        phone=client.phone,
        email=client.email,
        created_at=client.created_at,
        cars_count=cars_count,
        service_records_count=service_records_count,
    )


@ClientsRouter.post("", response_model=ClientResponse, status_code=status.HTTP_201_CREATED)
async def create_client(
    body: ClientCreate,
    current_user: User = Depends(require_approved_user),
    db: AsyncSession = Depends(get_async_db),
):
    client = Client(user_id=current_user.id, **body.model_dump())
    db.add(client)
    await db.commit()
    result = await db.execute(_build_client_select(current_user.id, client.id))
    return _row_to_response(result.one())


@ClientsRouter.get("", response_model=list[ClientResponse])
async def list_clients(
    current_user: User = Depends(require_approved_user),
    db: AsyncSession = Depends(get_async_db),
):
    result = await db.execute(_build_client_select(current_user.id))
    return [_row_to_response(row) for row in result.all()]


@ClientsRouter.get("/{client_id}", response_model=ClientResponse)
async def get_client(
    client_id: uuid.UUID,
    current_user: User = Depends(require_approved_user),
    db: AsyncSession = Depends(get_async_db),
):
    result = await db.execute(_build_client_select(current_user.id, client_id))
    row = result.one_or_none()
    if row is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Client not found")
    return _row_to_response(row)


@ClientsRouter.put("/{client_id}", response_model=ClientResponse)
async def update_client(
    client_id: uuid.UUID,
    body: ClientUpdate,
    current_user: User = Depends(require_approved_user),
    db: AsyncSession = Depends(get_async_db),
):
    result = await db.execute(
        select(Client).where(Client.id == client_id, Client.user_id == current_user.id)
    )
    client = result.scalar_one_or_none()
    if client is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Client not found")

    for field, value in body.model_dump(exclude_none=True).items():
        setattr(client, field, value)

    await db.commit()
    result = await db.execute(_build_client_select(current_user.id, client_id))
    return _row_to_response(result.one())


@ClientsRouter.get("/{client_id}/cars", response_model=list[CarResponse])
async def list_client_cars(
    client_id: uuid.UUID,
    current_user: User = Depends(require_approved_user),
    db: AsyncSession = Depends(get_async_db),
):
    client_result = await db.execute(
        select(Client).where(Client.id == client_id, Client.user_id == current_user.id)
    )
    if client_result.scalar_one_or_none() is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Client not found")

    result = await db.execute(
        select(Car)
        .where(Car.owner_id == client_id, Car.user_id == current_user.id)
        .options(selectinload(Car.owner))
    )
    return result.scalars().all()


@ClientsRouter.delete("/{client_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_client(
    client_id: uuid.UUID,
    current_user: User = Depends(require_approved_user),
    db: AsyncSession = Depends(get_async_db),
):
    result = await db.execute(
        select(Client).where(Client.id == client_id, Client.user_id == current_user.id)
    )
    client = result.scalar_one_or_none()
    if client is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Client not found")

    car_ids_result = await db.execute(
        select(Car.id).where(Car.owner_id == client_id, Car.user_id == current_user.id)
    )
    car_ids = car_ids_result.scalars().all()

    if car_ids:
        record_ids_result = await db.execute(
            select(ServiceRecord.id).where(ServiceRecord.car_id.in_(car_ids))
        )
        record_ids = record_ids_result.scalars().all()

        if record_ids:
            await db.execute(
                delete(ServiceRecordPart).where(ServiceRecordPart.service_record_id.in_(record_ids))
            )
            await db.execute(
                delete(ServiceRecord).where(ServiceRecord.id.in_(record_ids))
            )

        await db.execute(delete(Car).where(Car.id.in_(car_ids)))

    await db.delete(client)
    await db.commit()