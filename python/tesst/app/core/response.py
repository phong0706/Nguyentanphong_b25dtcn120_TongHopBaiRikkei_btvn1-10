from typing import Any, Optional
from fastapi.responses import JSONResponse

def success_response(
    data: Any = None, 
    message: str = "Success", 
    status_code: int = 200
) -> JSONResponse:
    """
    Standard successful response builder.
    """
    return JSONResponse(
        status_code=status_code,
        content={
            "success": True,
            "message": message,
            "data": data
        }
    )

def error_response(
    message: str = "An error occurred", 
    error_code: str = "BAD_REQUEST", 
    details: Optional[Any] = None, 
    status_code: int = 400
) -> JSONResponse:
    """
    Standard error response builder.
    """
    content = {
        "success": False,
        "message": message,
        "error_code": error_code
    }
    if details is not None:
        content["details"] = details
        
    return JSONResponse(
        status_code=status_code,
        content=content
    )
