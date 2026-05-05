from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from admin.router import AdminRouter
from auth.router import AuthRouter
from business.router import BusinessRouter
from cars.router import CarsRouter
from clients.router import ClientsRouter
from parts.router import PartsRouter
from service_records.router import ServiceRecordsRouter
from stations.router import StationsRouter
from workers.router import WorkersRouter
from health.router import HealthRouter
from settings import get_settings

_settings = get_settings()

app = FastAPI(swagger_ui_parameters={"withCredentials": True})

app.add_middleware(
    CORSMiddleware,
    allow_origins=_settings.cors_allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


_DOCS_PATHS = {"/docs", "/redoc", "/openapi.json", "/docs/oauth2-redirect"}
_SWAGGER_CSP = (
    "default-src 'none'; "
    "script-src 'self' cdn.jsdelivr.net 'unsafe-inline'; "
    "style-src 'self' cdn.jsdelivr.net 'unsafe-inline'; "
    "img-src 'self' data: fastapi.tiangolo.com; "
    "font-src 'self' cdn.jsdelivr.net data:; "
    "connect-src 'self'"
)
_API_CSP = "default-src 'none'"


@app.middleware("http")
async def security_headers_middleware(request: Request, call_next):
    response = await call_next(request)
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["Strict-Transport-Security"] = (
        "max-age=31536000; includeSubDomains"
    )
    response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
    response.headers["X-XSS-Protection"] = "0"
    response.headers["Content-Security-Policy"] = (
        _SWAGGER_CSP if request.url.path in _DOCS_PATHS else _API_CSP
    )
    return response


app.include_router(HealthRouter)
app.include_router(AuthRouter)
app.include_router(BusinessRouter)
app.include_router(ClientsRouter)
app.include_router(CarsRouter)
app.include_router(PartsRouter)
app.include_router(StationsRouter)
app.include_router(WorkersRouter)
app.include_router(ServiceRecordsRouter)
app.include_router(AdminRouter)
