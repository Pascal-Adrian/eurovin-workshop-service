import datetime
import uuid

from pydantic import BaseModel, Field

from workers.models import WorkerStatus


class WorkerCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    surname: str = Field(min_length=1, max_length=100)
    status: WorkerStatus = WorkerStatus.available
    started_working_date: datetime.date
    overall_experience: int = Field(ge=0)
    station_id: uuid.UUID | None = None


class WorkerUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=100)
    surname: str | None = Field(default=None, min_length=1, max_length=100)
    status: WorkerStatus | None = None
    started_working_date: datetime.date | None = None
    overall_experience: int | None = Field(default=None, ge=0)
    station_id: uuid.UUID | None = None


class WorkerResponse(BaseModel):
    id: uuid.UUID
    name: str
    surname: str
    status: WorkerStatus
    started_working_date: datetime.date
    overall_experience: int
    station_id: uuid.UUID | None

    model_config = {"from_attributes": True}