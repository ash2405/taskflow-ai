from typing import Any

from fastapi import FastAPI, Request
from fastapi.encoders import jsonable_encoder
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from loguru import logger

from app.core.expection import AppError
from app.core.logging import request_id_ctx


def _problem_response(
    request: Request,
    *,
    status_code: int,
    code: str,
    title: str,
    detail: str,
    problem_type: str = "about:blank",
    errors: Any = None,
) -> JSONResponse:
    payload: dict[str, Any] = {
        "type": problem_type,
        "title": title,
        "status": status_code,
        "detail": detail,
        "instance": str(request.url.path),
        "code": code,
        "request_id": request_id_ctx.get(),
    }
    if errors is not None:
        payload["errors"] = jsonable_encoder(errors)

    return JSONResponse(
        status_code=status_code,
        content=payload,
        media_type="application/problem+json",
    )


async def app_error_handler(request: Request, exc: Exception) -> JSONResponse:
    assert isinstance(exc, AppError)
    return _problem_response(
        request,
        status_code=exc.status_code,
        code=exc.code,
        title=exc.code.replace("_", " ").title(),
        detail=exc.message,
        problem_type=f"https://api.taskflow.local/errors/{exc.code.lower()}",
        errors=exc.details,
    )


async def validation_error_handler(request: Request, exc: Exception) -> JSONResponse:
    assert isinstance(exc, RequestValidationError)
    validation_errors = exc.errors()
    logger.warning(f"Validation error: {validation_errors}")
    return _problem_response(
        request,
        status_code=422,
        code="VALIDATION_ERROR",
        title="Validation Error",
        detail="Request validation failed",
        problem_type="https://api.taskflow.local/errors/validation_error",
        errors=validation_errors,
    )


async def unhandled_error_handler(request: Request, exc: Exception) -> JSONResponse:
    logger.exception(f"Unexpected exception: {exc}")
    return _problem_response(
        request,
        status_code=500,
        code="INTERNAL_SERVER_ERROR",
        title="Internal Server Error",
        detail="An unexpected error occurred",
        problem_type="https://api.taskflow.local/errors/internal_server_error",
    )


def register_exception_handlers(app: FastAPI) -> None:
    app.add_exception_handler(AppError, app_error_handler)
    app.add_exception_handler(RequestValidationError, validation_error_handler)
    app.add_exception_handler(Exception, unhandled_error_handler)
