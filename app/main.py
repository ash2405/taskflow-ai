
from fastapi import FastAPI

from app.core.config import setting
from app.api.v1.health import router as health_router

app = FastAPI(title=setting.app_name)

app.include_router(health_router, prefix= setting.api_v1_prefix)