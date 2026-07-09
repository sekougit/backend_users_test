import time
import logging
from starlette.middleware.base import BaseHTTPMiddleware

logger = logging.getLogger("user-service")


class LoggingMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request, call_next):
        start_time = time.time()
        response = await call_next(request)
        duration = round((time.time() - start_time) * 1000, 2)
        logger.info(f"{request.method} {request.url.path} - {response.status_code} - {duration}ms")
        return response