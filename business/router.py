from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from auth.dependencies import require_verified_user
from auth.models import User
from business.models import BusinessDetails
from business.schemas import BusinessDetailsCreate, BusinessDetailsResponse
from db import get_async_db

BusinessRouter = APIRouter(prefix="/business", tags=["Business"])


@BusinessRouter.post(
    "",
    response_model=BusinessDetailsResponse,
    status_code=status.HTTP_201_CREATED,
)
async def create_business_details(
    body: BusinessDetailsCreate,
    current_user: User = Depends(require_verified_user),
    db: AsyncSession = Depends(get_async_db),
):
    result = await db.execute(
        select(BusinessDetails).where(BusinessDetails.user_id == current_user.id)
    )
    if result.scalar_one_or_none() is not None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Business details already submitted",
        )

    details = BusinessDetails(user_id=current_user.id, **body.model_dump())
    db.add(details)
    await db.commit()
    await db.refresh(details)
    return details
