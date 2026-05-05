import uuid6
from db import Base
from sqlalchemy import Column, Date, DateTime, Float, ForeignKey, Integer, JSON, String, Uuid, func


class ServiceRecord(Base):
    __tablename__ = "service_records"

    id = Column(Uuid(as_uuid=True), primary_key=True, default=uuid6.uuid7)
    user_id = Column(
        Uuid(as_uuid=True),
        ForeignKey("users.id"),
        nullable=False,
        index=True,
    )
    car_id = Column(
        Uuid(as_uuid=True),
        ForeignKey("cars.id"),
        nullable=False,
        index=True,
    )
    worker_id = Column(
        Uuid(as_uuid=True),
        ForeignKey("workers.id"),
        nullable=True,
        index=True,
    )
    date = Column(Date, nullable=False)
    odometer = Column(Integer, nullable=False)
    admitted_at = Column(DateTime(timezone=True), nullable=False)
    finished_at = Column(DateTime(timezone=True), nullable=True)
    labour_hours = Column(Float, nullable=False)
    codes = Column(JSON, nullable=False, default=list)
    notes = Column(String, nullable=True)
    created_at = Column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )
    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False,
    )


class ServiceRecordPart(Base):
    __tablename__ = "service_record_parts"

    service_record_id = Column(
        Uuid(as_uuid=True),
        ForeignKey("service_records.id"),
        primary_key=True,
    )
    part_id = Column(
        Uuid(as_uuid=True),
        ForeignKey("parts.id"),
        primary_key=True,
    )
