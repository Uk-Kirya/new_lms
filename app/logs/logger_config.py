from typing import Optional
from loguru import logger
import sys
from starlette.requests import Request

logger.remove()

LOG_FORMAT = (
    "{time:YYYY-MM-DD HH:mm:ss} | "
    "{level} | "
    "{extra[ip]} | "
    "{extra[method]} {extra[path]} | "
    "{extra[status]} | "
    "{extra[user_agent]} | "
    "{message}"
)

logger.add(
    sys.stdout,
    level="INFO",
    format=LOG_FORMAT,
    backtrace=True,
)

logger.add(
    "app/logs/debug.log",
    filter=lambda record: record["level"].name in ["DEBUG", "INFO"],
    level="DEBUG",
    format=LOG_FORMAT,
    rotation="10 MB",
    retention="30 days",
    compression="zip",
    backtrace=True,
)

logger.add(
    "app/logs/errors.log",
    level="ERROR",
    format=LOG_FORMAT,
    rotation="10 MB",
    retention="30 days",
    compression="zip",
    backtrace=True,
    diagnose=True,
)


def log_error(request: Optional[Request], error: Exception):
    """Логирование ошибки с контекстом запроса."""

    if request:
        logger.bind(
            ip=request.client.host if request.client else "-",
            method=request.method,
            path=request.url.path,
            status=500,
            user_agent=request.headers.get("user-agent", "-"),
        ).error(f"ОШИБКА: {str(error)}")

    else:
        logger.error(f"ОШИБКА: {str(error)}")