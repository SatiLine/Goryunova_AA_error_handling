import sys
import json
import uuid

from fastapi import Request
from loguru import logger
from app.config import settings

import os

os.makedirs("logs", exist_ok=True)

logger.remove()  # важно, чтобы не было дублей

logger.add(
    "app.log",
    rotation="00:00",   # ежедневная ротация
    retention="7 days", # хранение логов
    compression="zip",  # сжатие старых логов
    format="{time} | {level} | {message}",
)

# ротация по размеру 10 MB
logger.add(
    "app.log",
    rotation="10 MB",
    retention="7 days",
    compression="zip",
    format="{time} | {level} | {message}",
)

SENSITIVE_HEADERS = {
    "authorization",
    "cookie",
    "set-cookie",
    "x-api-key"
}

SENSITIVE_BODY_FIELDS = {
    "password",
    "token",
    "refresh_token",
    "secret",
}

def mask_sensitive_data(data: dict, mask: str = "***") -> dict:
    """Рекурсивно маскирует чувствительные поля в JSON."""

    if not isinstance(data, dict):
        return data

    result = {}

    for key, value in data.items():
        key_lower = key.lower()

        if key_lower in SENSITIVE_BODY_FIELDS:
            result[key] = mask

        elif isinstance(value, dict):
            result[key] = mask_sensitive_data(value, mask)

        elif isinstance(value, list):
            result[key] = [
                mask_sensitive_data(v, mask) if isinstance(v, dict) else v
                for v in value
            ]

        else:
            result[key] = value

    return result


def mask_headers(headers: dict) -> dict:
    """Маскирует чувствительные заголовки."""

    masked = {}

    for key, value in headers.items():
        if key.lower() in SENSITIVE_HEADERS:
            masked[key] = "***"
        else:
            masked[key] = value

    return masked

async def get_request_body(request: Request, max_bytes: int = 2048) -> str:
    """Безопасно извлекает тело запроса."""

    try:
        body = await request.body()

        if len(body) > max_bytes:
            truncated = body[:max_bytes].decode("utf-8", errors="replace")
            return f"[TRUNCATED] {truncated}"

        return body.decode("utf-8", errors="replace")

    except Exception:
        return "[UNABLE TO READ BODY]"

async def log_error(
    request: Request,
    exc: Exception,
    status_code: int,
    request_id: str = None
):
    """Логирует ошибку с полным контекстом запроса."""

    if request_id is None:
        request_id = getattr(request.state, "request_id", str(uuid.uuid4()))

    # Безопасное извлечение данных запроса
    try:
        method = request.method
        url = str(request.url)

        client_host = request.client.host if request.client else None
        client_port = request.client.port if request.client else None

        headers = mask_headers(dict(request.headers))
        query_params = dict(request.query_params)
        path_params = dict(request.path_params)
        cookies = dict(request.cookies) if request.cookies else {}

        # Получаем тело (только для методов, где тело ожидается)
        body = None

        if method in ("POST", "PUT", "PATCH"):
            body = await get_request_body(request)

            # Пытаемся распарсить JSON для маскирования полей
            if body and not body.startswith("[TRUNCATED]") and not body.startswith("[UNABLE"):
                try:
                    body_json = json.loads(body)
                    body_masked = mask_sensitive_data(body_json)
                    body = json.dumps(body_masked, ensure_ascii=False)
                except Exception:
                    pass

    except Exception as e:
        # Фолбэк – не даём упасть логгеру
        logger.error(f"Failed to extract request context: {e}")

        method = None
        url = None
        client_host = None
        client_port = None
        headers = {}
        query_params = {}
        path_params = {}
        cookies = {}
        body = None

    # Основной лог
    logger.bind(
        request_id=request_id,
        method=method,
        path=url,
        client_host=client_host,
        client_port=client_port,
        query_params=query_params,
        path_params=path_params,
        headers=headers,
        cookies=cookies,
        body=body,
        status_code=status_code,
        error_type=type(exc).__name__,
        error_message=str(exc)
    ).opt(exception=exc).error("Request error")

def setup_logging():
    logger.remove()

    logger.add(
        sys.stdout,
        format="{time:YYYY-MM-DD HH:mm:ss.SSS} | {level:<8} | {message}",
        level=settings.log_level,
        colorize=True
    )

    logger.add(
        settings.log_file,
        rotation="1 day",
        retention="7 days",
        compression="gz",
        serialize=True,
        level="ERROR",
        enqueue=True
    )

setup_logging()