import datetime
import re
import uuid

from pydantic import BaseModel, EmailStr, Field, field_validator

_PHONE_PATTERN = re.compile(r"^\+[1-9]\d{6,14}$")


class ClientCreate(BaseModel):
    full_name: str = Field(min_length=1, max_length=200)
    phone: str = Field(min_length=7, max_length=20)
    email: EmailStr

    @field_validator("phone")
    @classmethod
    def valid_phone(cls, v: str) -> str:
        if not _PHONE_PATTERN.match(v):
            raise ValueError("Phone must be in E.164 format (e.g. +40712345678)")
        return v


class ClientUpdate(BaseModel):
    full_name: str | None = Field(default=None, min_length=1, max_length=200)
    phone: str | None = Field(default=None, min_length=7, max_length=20)
    email: EmailStr | None = None

    @field_validator("phone")
    @classmethod
    def valid_phone(cls, v: str | None) -> str | None:
        if v is not None and not _PHONE_PATTERN.match(v):
            raise ValueError("Phone must be in E.164 format (e.g. +40712345678)")
        return v


class ClientSummary(BaseModel):
    id: uuid.UUID
    full_name: str
    phone: str
    email: str
    created_at: datetime.datetime

    model_config = {"from_attributes": True}


class ClientResponse(ClientSummary):
    cars_count: int
    service_records_count: int