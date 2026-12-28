from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api import health
from videoportal_core.settings import get_settings

settings = get_settings()
app = FastAPI(
    title=settings.app_name,
    docs_url="/api/docs" if settings.enable_api_docs else None,
    openapi_url="/api/openapi.json" if settings.enable_api_docs else None,
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origin_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health.router, prefix="/api")
