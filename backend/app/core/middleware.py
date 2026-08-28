import time
import uuid
from typing import Callable
from fastapi import Request, Response
from starlette.middleware.base import BaseHTTPMiddleware
import logging

logger = logging.getLogger("restaurantos.api")


class RequestIdMiddleware(BaseHTTPMiddleware):
    """Assigns and injects a unique X-Request-ID header to every incoming HTTP request."""

    async def dispatch(self, request: Request, call_next: Callable) -> Response:
        request_id = request.headers.get("X-Request-ID", str(uuid.uuid4()))
        request.state.request_id = request_id

        start_time = time.time()
        response = await call_next(request)
        process_time = (time.time() - start_time) * 1000

        response.headers["X-Request-ID"] = request_id
        response.headers["X-Process-Time-Ms"] = f"{process_time:.2f}"

        logger.info(
            f"method={request.method} path={request.url.path} status={response.status_code} "
            f"latency={process_time:.2f}ms request_id={request_id}"
        )
        return response
