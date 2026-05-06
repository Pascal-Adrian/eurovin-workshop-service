import uuid

from pydantic import BaseModel, Field


class PartCreate(BaseModel):
    name: str = Field(min_length=1, max_length=200)
    code: str = Field(min_length=1, max_length=50)
    description: str | None = Field(default=None, max_length=500)


class PartUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=200)
    code: str | None = Field(default=None, min_length=1, max_length=50)
    description: str | None = Field(default=None, max_length=500)


class PartResponse(BaseModel):
    id: uuid.UUID
    name: str
    code: str
    description: str | None

    model_config = {"from_attributes": True}
