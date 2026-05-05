import datetime

import httpx
from fastapi import HTTPException, status

from settings import get_settings


def _client() -> httpx.AsyncClient:
    settings = get_settings()
    return httpx.AsyncClient(
        base_url=settings.records_service_url.rstrip("/"),
        headers={"Authorization": f"Bearer {settings.records_service_api_key.get_secret_value()}"},
    )


async def get_service_actions() -> list[dict]:
    async with _client() as client:
        try:
            response = await client.get("/records/service-actions")
            response.raise_for_status()
        except httpx.HTTPError as exc:
            raise HTTPException(
                status_code=status.HTTP_502_BAD_GATEWAY,
                detail=f"Records service error: {exc}",
            )
    return response.json()


async def post_record(date: datetime.date, vin: str, codes: list[int], mileage: int) -> None:
    async with _client() as client:
        try:
            response = await client.post(
                "/records",
                json={
                    "date": date.isoformat(),
                    "vin": vin,
                    "service_action_codes": codes,
                    "mileage": mileage,
                },
            )
            response.raise_for_status()
        except httpx.HTTPError as exc:
            raise HTTPException(
                status_code=status.HTTP_502_BAD_GATEWAY,
                detail=f"Records service error: {exc}",
            )


async def search_records(vin: str) -> list[dict]:
    async with _client() as client:
        try:
            response = await client.post("/records/search", json={"vin": vin})
            response.raise_for_status()
        except httpx.HTTPError as exc:
            raise HTTPException(
                status_code=status.HTTP_502_BAD_GATEWAY,
                detail=f"Records service error: {exc}",
            )
    return response.json()
