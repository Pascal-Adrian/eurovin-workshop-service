from pydantic import BaseModel


class HealthResponse(BaseModel):
    sync_connection: str
    async_connection: str
    redis_connection: str
