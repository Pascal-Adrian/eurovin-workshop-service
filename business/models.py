import uuid6
from db import Base
from sqlalchemy import Column, DateTime, ForeignKey, String, Uuid, func


class BusinessDetails(Base):
    __tablename__ = "business_details"

    user_id = Column(
        Uuid(as_uuid=True),
        ForeignKey("users.id"),
        primary_key=True,
    )
    company_name = Column(String(255), nullable=False)
    vat_number = Column(String(20), nullable=False)
    registration_number = Column(String(100), nullable=False)
    legal_form = Column(String(50), nullable=False)
    street_address = Column(String(255), nullable=False)
    city = Column(String(100), nullable=False)
    postal_code = Column(String(20), nullable=False)
    country = Column(String(2), nullable=False)
    phone = Column(String(20), nullable=False)
    created_at = Column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )
    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False,
    )
