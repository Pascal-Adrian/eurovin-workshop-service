import datetime
import uuid

from pydantic import BaseModel, Field


class ServiceActionResponse(BaseModel):
    code: int
    name: str


class ExternalRecord(BaseModel):
    date: datetime.date
    vin: str
    service_action_codes: list[int]
    mileage: int | None = None


class PartInRecord(BaseModel):
    id: uuid.UUID
    name: str
    code: str
    description: str | None

    model_config = {"from_attributes": True}


class PartInput(BaseModel):
    name: str = Field(min_length=1, max_length=200)
    code: str = Field(min_length=1, max_length=50)
    description: str | None = Field(default=None, max_length=500)


class ServiceRecordCreate(BaseModel):
    car_id: uuid.UUID
    worker_id: uuid.UUID | None = None
    date: datetime.date
    odometer: int = Field(ge=0)
    admitted_at: datetime.datetime
    finished_at: datetime.datetime | None = None
    labour_hours: float = Field(ge=0)
    codes: list[int] = []
    notes: str | None = None
    parts: list[PartInput] = []


class ServiceRecordUpdate(BaseModel):
    worker_id: uuid.UUID | None = None
    date: datetime.date | None = None
    odometer: int | None = Field(default=None, ge=0)
    admitted_at: datetime.datetime | None = None
    finished_at: datetime.datetime | None = None
    labour_hours: float | None = Field(default=None, ge=0)
    codes: list[int] | None = None
    notes: str | None = None
    parts: list[PartInput] | None = None


class ServiceRecordResponse(BaseModel):
    id: uuid.UUID
    car_id: uuid.UUID
    worker_id: uuid.UUID | None
    date: datetime.date
    odometer: int
    admitted_at: datetime.datetime
    finished_at: datetime.datetime | None
    labour_hours: float
    codes: list[int]
    notes: str | None
    parts: list[PartInRecord]


class ServiceRecordListItem(BaseModel):
    joined: bool
    local: ServiceRecordResponse | None
    external: ExternalRecord | None
