import uuid

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from auth.dependencies import require_approved_user
from auth.models import User
from clients.models import Client
from clients.schemas import ClientCreate, ClientResponse, ClientUpdate
from db import get_async_db

ClientsRouter = APIRouter(prefix="/clients", tags=["Clients"])


@ClientsRouter.post("", response_model=ClientResponse, status_code=status.HTTP_201_CREATED)
async def create_client(
    body: ClientCreate,
    current_user: User = Depends(require_approved_user),
    db: AsyncSession = Depends(get_async_db),
):
    client = Client(user_id=current_user.id, **body.model_dump())
    db.add(client)
    await db.commit()
    await db.refresh(client)
    return client


@ClientsRouter.get("", response_model=list[ClientResponse])
async def list_clients(
    current_user: User = Depends(require_approved_user),
    db: AsyncSession = Depends(get_async_db),
):
    result = await db.execute(
        select(Client).where(Client.user_id == current_user.id)
    )
    return result.scalars().all()


@ClientsRouter.get("/{client_id}", response_model=ClientResponse)
async def get_client(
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
    return client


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
    await db.refresh(client)
    return client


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

    await db.delete(client)
    await db.commit()