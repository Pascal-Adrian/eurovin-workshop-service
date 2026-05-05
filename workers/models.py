import enum

import uuid6
from db import Base
from sqlalchemy import Column, Date, DateTime, Enum, ForeignKey, Integer, String, Uuid, func


class WorkerStatus(str, enum.Enum):
    working = "working"
    available = "available"
    on_break = "on_break"
    off_duty = "off_duty"


class Worker(Base):
    __tablename__ = "workers"

    id = Column(Uuid(as_uuid=True), primary_key=True, default=uuid6.uuid7)
    user_id = Column(
        Uuid(as_uuid=True),
        ForeignKey("users.id"),
        nullable=False,
        index=True,
    )
    name = Column(String(100), nullable=False)
    surname = Column(String(100), nullable=False)
    status = Column(
        Enum(WorkerStatus, name="workerstatus"),
        nullable=False,
        default=WorkerStatus.available,
    )
    started_working_date = Column(Date, nullable=False)
    overall_experience = Column(Integer, nullable=False)
    station_id = Column(
        Uuid(as_uuid=True),
        ForeignKey("stations.id"),
        nullable=True,
        index=True,
    )
    created_at = Column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )
    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False,
    )