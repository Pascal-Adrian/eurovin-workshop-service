import uuid6
from db import Base
from sqlalchemy import Column, DateTime, ForeignKey, Integer, String, Uuid, func
from sqlalchemy.orm import relationship


class Car(Base):
    __tablename__ = "cars"

    id = Column(Uuid(as_uuid=True), primary_key=True, default=uuid6.uuid7)
    user_id = Column(
        Uuid(as_uuid=True),
        ForeignKey("users.id"),
        nullable=False,
        index=True,
    )
    vin = Column(String(17), nullable=False)
    make = Column(String(100), nullable=False)
    model = Column(String(100), nullable=False)
    year = Column(Integer, nullable=False)
    mileage = Column(Integer, nullable=False)
    owner_id = Column(
        Uuid(as_uuid=True),
        ForeignKey("clients.id"),
        nullable=True,
        index=True,
    )
    owner = relationship("Client", foreign_keys=[owner_id], lazy="raise")
    created_at = Column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )
    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False,
    )
