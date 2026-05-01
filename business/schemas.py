import re

from pydantic import BaseModel, Field, field_validator

_EU_COUNTRY_CODES = {
    "AT", "BE", "BG", "HR", "CY", "CZ", "DK", "EE", "FI", "FR",
    "DE", "GR", "HU", "IE", "IT", "LV", "LT", "LU", "MT", "NL",
    "PL", "PT", "RO", "SK", "SI", "ES", "SE",
}

# EU VAT number format per country
_VAT_PATTERN = re.compile(
    r"^("
    r"ATU\d{8}|"
    r"BE[01]\d{9}|"
    r"BG\d{9,10}|"
    r"HR\d{11}|"
    r"CY\d{8}[A-Z]|"
    r"CZ\d{8,10}|"
    r"DK\d{8}|"
    r"EE\d{9}|"
    r"FI\d{8}|"
    r"FR[A-Z0-9]{2}\d{9}|"
    r"DE\d{9}|"
    r"EL\d{9}|"  # Greece uses EL prefix for VAT
    r"HU\d{8}|"
    r"IE\d{7}[A-Z]{1,2}|"
    r"IT\d{11}|"
    r"LV\d{11}|"
    r"LT(\d{9}|\d{12})|"
    r"LU\d{8}|"
    r"MT\d{8}|"
    r"NL\d{9}B\d{2}|"
    r"PL\d{10}|"
    r"PT\d{9}|"
    r"RO\d{2,10}|"
    r"SK\d{10}|"
    r"SI\d{8}|"
    r"ES[A-Z0-9]\d{7}[A-Z0-9]|"
    r"SE\d{12}"
    r")$"
)

_PHONE_PATTERN = re.compile(r"^\+[1-9]\d{6,14}$")


class BusinessDetailsCreate(BaseModel):
    company_name: str = Field(min_length=1, max_length=255)
    vat_number: str = Field(min_length=4, max_length=20)
    registration_number: str = Field(min_length=1, max_length=100)
    legal_form: str = Field(min_length=1, max_length=50)
    street_address: str = Field(min_length=1, max_length=255)
    city: str = Field(min_length=1, max_length=100)
    postal_code: str = Field(min_length=1, max_length=20)
    country: str = Field(min_length=2, max_length=2)
    phone: str = Field(min_length=7, max_length=20)

    @field_validator("country")
    @classmethod
    def must_be_eu_country(cls, v: str) -> str:
        code = v.upper()
        if code not in _EU_COUNTRY_CODES:
            raise ValueError("Country must be an EU member state (ISO 3166-1 alpha-2)")
        return code

    @field_validator("vat_number")
    @classmethod
    def valid_eu_vat(cls, v: str) -> str:
        normalized = v.upper().replace(" ", "").replace("-", "")
        if not _VAT_PATTERN.match(normalized):
            raise ValueError("Invalid EU VAT number format")
        return normalized

    @field_validator("phone")
    @classmethod
    def valid_phone(cls, v: str) -> str:
        if not _PHONE_PATTERN.match(v):
            raise ValueError("Phone must be in E.164 format (e.g. +40712345678)")
        return v


class BusinessDetailsResponse(BaseModel):
    company_name: str
    vat_number: str
    registration_number: str
    legal_form: str
    street_address: str
    city: str
    postal_code: str
    country: str
    phone: str

    model_config = {"from_attributes": True}