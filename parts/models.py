import uuid6
from db import Base
from sqlalchemy import Column, DateTime, ForeignKey, String, Uuid, func


class Part(Base):
    __tablename__ = "parts"

    id = Column(Uuid(as_uuid=True), primary_key=True, default=uuid6.uuid7)
    user_id = Column(
        Uuid(as_uuid=True),
        ForeignKey("users.id"),
        nullable=False,
        index=True,
    )
    name = Column(String(200), nullable=False)
    code = Column(String(50), nullable=False)
    description = Column(String(500), nullable=True)
    created_at = Column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )
    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False,
    )
