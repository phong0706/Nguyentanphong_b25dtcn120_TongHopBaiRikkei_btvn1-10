from fastapi import Request
from fastapi.exceptions import RequestValidationError
from app.core.response import error_response

class APIException(Exception):
    def __init__(
        self, 
        message: str, 
        error_code: str = "INTERNAL_SERVER_ERROR", 
        status_code: int = 500,
        details: any = None
    ):
        self.message = message
        self.error_code = error_code
        self.status_code = status_code
        self.details = details
        super().__init__(self.message)

class NotFoundException(APIException):
    def __init__(self, message: str = "Resource not found", error_code: str = "RESOURCE_NOT_FOUND", details: any = None):
        super().__init__(message, error_code, 404, details)

class BadRequestException(APIException):
    def __init__(self, message: str = "Bad request", error_code: str = "BAD_REQUEST", details: any = None):
        super().__init__(message, error_code, 400, details)

class UnauthorizedException(APIException):
    def __init__(self, message: str = "Unauthorized", error_code: str = "UNAUTHORIZED", details: any = None):
        super().__init__(message, error_code, 401, details)

class ForbiddenException(APIException):
    def __init__(self, message: str = "Forbidden", error_code: str = "FORBIDDEN", details: any = None):
        super().__init__(message, error_code, 403, details)

class ConflictException(APIException):
    def __init__(self, message: str = "Resource conflict", error_code: str = "CONFLICT", details: any = None):
        super().__init__(message, error_code, 409, details)


# Global Exception Handlers
async def api_exception_handler(request: Request, exc: APIException):
    return error_response(
        message=exc.message,
        error_code=exc.error_code,
        details=exc.details,
        status_code=exc.status_code
    )

async def validation_exception_handler(request: Request, exc: RequestValidationError):
    # Process Pydantic validation errors into a cleaner structure
    details = []
    for err in exc.errors():
        details.append({
            "field": " -> ".join([str(loc) for loc in err["loc"] if loc != "body"]),
            "issue": err["msg"]
        })
    return error_response(
        message="Validation failed",
        error_code="VALIDATION_ERROR",
        details=details,
        status_code=422
    )

async def generic_exception_handler(request: Request, exc: Exception):
    return error_response(
        message="An unexpected error occurred. Please try again later.",
        error_code="INTERNAL_SERVER_ERROR",
        details=str(exc),
        status_code=500
    )
