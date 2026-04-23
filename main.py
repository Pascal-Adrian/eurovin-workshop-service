from fastapi import FastAPI
from routers.health import HealthRouter

app = FastAPI()

app.include_router(HealthRouter)
