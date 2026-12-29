from contextvars import ContextVar
from pathlib import Path
import sys
from loguru import logger

request_id_ctx: ContextVar[str] = ContextVar("request_id", default="-")


def _inject_request_id(record: dict) -> None:
    record["extra"]["request_id"] = request_id_ctx.get()


def setup_logging(
    log_level: str = "INFO",
    log_dir: str = "logs",
    log_json: bool = False,
) -> None:
    log_path = Path(log_dir)
    log_path.mkdir(parents=True, exist_ok=True)

    logger.remove()
    logger.configure(patcher=_inject_request_id)

    level = log_level.upper()
    fmt = (
        "<green>{time:YYYY-MM-DD HH:mm:ss}</green> | "
        "<level>{level: <8}</level> | "
        "req={extra[request_id]} | "
        "<cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> | "
        "<level>{message}</level>"
    )

    if log_json:
        logger.add(
            sys.stdout,
            level=level,
            serialize=True,
            enqueue=True,
            backtrace=False,
            diagnose=False,
        )
        logger.add(
            log_path / "app.log",
            level=level,
            serialize=True,
            rotation="10 MB",
            retention="14 days",
            compression="gz",
            enqueue=True,
            backtrace=False,
            diagnose=False,
        )
    else:
        logger.add(
            sys.stdout,
            level=level,
            format=fmt,
            enqueue=True,
        )
        logger.add(
            log_path / "app.log",
            level=level,
            format=fmt,
            rotation="10 MB",
            retention="14 days",
            compression="gz",
            enqueue=True,
        )
