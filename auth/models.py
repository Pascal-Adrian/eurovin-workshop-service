import enum

import uuid6
from db import Base
from sqlalchemy import Boolean, Column, DateTime, Enum, ForeignKey, String, Uuid, func
from sqlalchemy.orm import relationship


class UserRole(str, enum.Enum):
    admin = "admin"
    user = "user"


class User(Base):
    __tablename__ = "users"

    id = Column(Uuid(as_uuid=True), primary_key=True, default=uuid6.uuid7)
    email = Column(String(255), unique=True, nullable=False)
    name = Column(String(100), nullable=False, server_default="")
    surname = Column(String(100), nullable=False, server_default="")
    password_hash = Column(String(255), nullable=False)
    role = Column(
        Enum(UserRole, name="userrole"), nullable=False, default=UserRole.user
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
    deleted_at = Column(DateTime(timezone=True), nullable=True)
    email_verified_at = Column(DateTime(timezone=True), nullable=True)
    verification_jti = Column(String(64), nullable=True)
    is_approved = Column(Boolean, nullable=False, default=False)
    approved_at = Column(DateTime(timezone=True), nullable=True)
    approved_by = Column(Uuid(as_uuid=True), ForeignKey("users.id"), nullable=True)
    rejected_at = Column(DateTime(timezone=True), nullable=True)
    rejection_reason = Column(String(500), nullable=True)
    rejected_by = Column(Uuid(as_uuid=True), ForeignKey("users.id"), nullable=True)

    business_details = relationship(
        "BusinessDetails", foreign_keys="BusinessDetails.user_id", uselist=False, lazy="selectin"
    )
