import uuid

from pydantic import BaseModel, Field

from clients.schemas import ClientResponse


class CarCreate(BaseModel):
    vin: str = Field(min_length=17, max_length=17)
    make: str = Field(min_length=1, max_length=100)
    model: str = Field(min_length=1, max_length=100)
    year: int = Field(ge=1886, le=2100)
    mileage: int = Field(ge=0)
    owner_id: uuid.UUID | None = None


class CarUpdate(BaseModel):
    vin: str | None = Field(default=None, min_length=17, max_length=17)
    make: str | None = Field(default=None, min_length=1, max_length=100)
    model: str | None = Field(default=None, min_length=1, max_length=100)
    year: int | None = Field(default=None, ge=1886, le=2100)
    mileage: int | None = Field(default=None, ge=0)
    owner_id: uuid.UUID | None = None


class CarResponse(BaseModel):
    id: uuid.UUID
    vin: str
    make: str
    model: str
    year: int
    mileage: int
    owner_id: uuid.UUID | None
    owner: ClientResponse | None

    model_config = {"from_attributes": True}
