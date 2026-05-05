import uuid

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import delete, select
from sqlalchemy.ext.asyncio import AsyncSession

from auth.dependencies import require_approved_user
from auth.models import User
from cars.models import Car
from db import get_async_db
from parts.models import Part
from service_records import external
from service_records.models import ServiceRecord, ServiceRecordPart
from service_records.schemas import (
    ExternalRecord,
    PartInRecord,
    ServiceActionResponse,
    ServiceRecordCreate,
    ServiceRecordListItem,
    ServiceRecordResponse,
    ServiceRecordUpdate,
)
from workers.models import Worker

ServiceRecordsRouter = APIRouter(prefix="/service-records", tags=["Service Records"])


async def _load_record_response(
    record: ServiceRecord, db: AsyncSession
) -> ServiceRecordResponse:
    parts_result = await db.execute(
        select(Part)
        .join(ServiceRecordPart, ServiceRecordPart.part_id == Part.id)
        .where(ServiceRecordPart.service_record_id == record.id)
    )
    parts = parts_result.scalars().all()
    return ServiceRecordResponse(
        id=record.id,
        car_id=record.car_id,
        worker_id=record.worker_id,
        date=record.date,
        odometer=record.odometer,
        admitted_at=record.admitted_at,
        finished_at=record.finished_at,
        labour_hours=record.labour_hours,
        codes=record.codes or [],
        notes=record.notes,
        parts=[PartInRecord.model_validate(p) for p in parts],
    )


def _join_records(
    local: list[ServiceRecordResponse],
    external_records: list[ExternalRecord],
) -> list[ServiceRecordListItem]:
    used: set[int] = set()
    result: list[ServiceRecordListItem] = []

    for loc in local:
        local_codes = sorted(loc.codes)
        matched: ExternalRecord | None = None
        for i, ext in enumerate(external_records):
            if i in used:
                continue
            if ext.date == loc.date and sorted(ext.service_action_codes) == local_codes and ext.mileage == loc.odometer:
                matched = ext
                used.add(i)
                break
        result.append(ServiceRecordListItem(joined=matched is not None, local=loc, external=matched))

    for i, ext in enumerate(external_records):
        if i not in used:
            result.append(ServiceRecordListItem(joined=False, local=None, external=ext))

    return result


# registered before /{record_id} to avoid path conflict
@ServiceRecordsRouter.get("/actions", response_model=list[ServiceActionResponse])
async def list_service_actions(
    _: User = Depends(require_approved_user),
):
    return await external.get_service_actions()


@ServiceRecordsRouter.post("", response_model=ServiceRecordResponse, status_code=status.HTTP_201_CREATED)
async def create_service_record(
    body: ServiceRecordCreate,
    current_user: User = Depends(require_approved_user),
    db: AsyncSession = Depends(get_async_db),
):
    car_result = await db.execute(
        select(Car).where(Car.id == body.car_id, Car.user_id == current_user.id)
    )
    car = car_result.scalar_one_or_none()
    if car is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Car not found")

    if body.worker_id is not None:
        worker_result = await db.execute(
            select(Worker).where(Worker.id == body.worker_id, Worker.user_id == current_user.id)
        )
        if worker_result.scalar_one_or_none() is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Worker not found")

    data = body.model_dump(exclude={"parts"})
    record = ServiceRecord(user_id=current_user.id, **data)
    db.add(record)
    await db.flush()

    for part_data in body.parts:
        part = Part(user_id=current_user.id, **part_data.model_dump())
        db.add(part)
        await db.flush()
        db.add(ServiceRecordPart(service_record_id=record.id, part_id=part.id))

    await db.flush()

    if record.odometer > car.mileage:
        car.mileage = record.odometer

    await external.post_record(record.date, car.vin, record.codes or [], record.odometer)

    await db.commit()
    await db.refresh(record)
    return await _load_record_response(record, db)


@ServiceRecordsRouter.get("", response_model=list[ServiceRecordListItem])
async def list_service_records(
    car_id: uuid.UUID = Query(...),
    current_user: User = Depends(require_approved_user),
    db: AsyncSession = Depends(get_async_db),
):
    car_result = await db.execute(
        select(Car).where(Car.id == car_id, Car.user_id == current_user.id)
    )
    car = car_result.scalar_one_or_none()
    if car is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Car not found")

    records_result = await db.execute(
        select(ServiceRecord).where(
            ServiceRecord.car_id == car_id,
            ServiceRecord.user_id == current_user.id,
        )
    )
    records = records_result.scalars().all()
    local = [await _load_record_response(r, db) for r in records]

    raw_external = await external.search_records(car.vin)
    external_records = [ExternalRecord.model_validate(e) for e in raw_external]

    return _join_records(local, external_records)


@ServiceRecordsRouter.get("/{record_id}", response_model=ServiceRecordResponse)
async def get_service_record(
    record_id: uuid.UUID,
    current_user: User = Depends(require_approved_user),
    db: AsyncSession = Depends(get_async_db),
):
    result = await db.execute(
        select(ServiceRecord).where(
            ServiceRecord.id == record_id,
            ServiceRecord.user_id == current_user.id,
        )
    )
    record = result.scalar_one_or_none()
    if record is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Service record not found")
    return await _load_record_response(record, db)


@ServiceRecordsRouter.put("/{record_id}", response_model=ServiceRecordResponse)
async def update_service_record(
    record_id: uuid.UUID,
    body: ServiceRecordUpdate,
    current_user: User = Depends(require_approved_user),
    db: AsyncSession = Depends(get_async_db),
):
    result = await db.execute(
        select(ServiceRecord).where(
            ServiceRecord.id == record_id,
            ServiceRecord.user_id == current_user.id,
        )
    )
    record = result.scalar_one_or_none()
    if record is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Service record not found")

    data = body.model_dump(exclude_unset=True)
    parts_input = data.pop("parts", None)

    if "worker_id" in data and data["worker_id"] is not None:
        worker_result = await db.execute(
            select(Worker).where(Worker.id == data["worker_id"], Worker.user_id == current_user.id)
        )
        if worker_result.scalar_one_or_none() is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Worker not found")

    for field, value in data.items():
        setattr(record, field, value)

    if "odometer" in data:
        car_result = await db.execute(
            select(Car).where(Car.id == record.car_id, Car.user_id == current_user.id)
        )
        car = car_result.scalar_one_or_none()
        if car is not None and data["odometer"] > car.mileage:
            car.mileage = data["odometer"]

    if parts_input is not None:
        await db.execute(
            delete(ServiceRecordPart).where(
                ServiceRecordPart.service_record_id == record.id
            )
        )
        for part_data in parts_input:
            part = Part(user_id=current_user.id, **part_data)
            db.add(part)
            await db.flush()
            db.add(ServiceRecordPart(service_record_id=record.id, part_id=part.id))

    await db.commit()
    await db.refresh(record)
    return await _load_record_response(record, db)


@ServiceRecordsRouter.delete("/{record_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_service_record(
    record_id: uuid.UUID,
    current_user: User = Depends(require_approved_user),
    db: AsyncSession = Depends(get_async_db),
):
    result = await db.execute(
        select(ServiceRecord).where(
            ServiceRecord.id == record_id,
            ServiceRecord.user_id == current_user.id,
        )
    )
    record = result.scalar_one_or_none()
    if record is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Service record not found")

    await db.execute(
        delete(ServiceRecordPart).where(ServiceRecordPart.service_record_id == record.id)
    )
    await db.delete(record)
    await db.commit()
