import time
import logging
from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware

# Set up logging configuration
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("api_request_logger")

class LoggingMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        start_time = time.time()
        
        # Log request basic info
        logger.info(f"Incoming request: {request.method} {request.url.path}")
        
        # Execute request
        response = await call_next(request)
        
        process_time = time.time() - start_time
        response.headers["X-Process-Time"] = f"{process_time:.4f}s"
        
        # Log response status
        logger.info(
            f"Completed request: {request.method} {request.url.path} "
            f"with Status: {response.status_code} in {process_time:.4f}s"
        )
        
        return response
