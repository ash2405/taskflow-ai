
from fastapi import FastAPI

from app.core.lifespan import lifespan
from app.core.config import setting
from app.api.v1.health import router as health_router
from app.core.logging import setup_logging
from app.core.middleware import RequestContextMiddleware
from app.core.exception_handlers import register_exception_handlers

app = FastAPI(
    title=setting.app_name,
    lifespan=lifespan,
    debug=setting.debug
    
    )

setup_logging(log_level=setting.log_level,log_dir=setting.log_dir)

app.add_middleware(RequestContextMiddleware)

register_exception_handlers(app)

app.include_router(health_router, prefix= setting.api_v1_prefix)