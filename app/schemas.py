import re
from pydantic import BaseModel, EmailStr, Field, field_validator, conint, constr
from typing import Optional, Any, List

class UserCreate(BaseModel):
    username: str = Field(..., min_length=3, max_length=50)
    age: int
    email: str
    password: str

    @field_validator("password")
    @classmethod
    def validate_password(cls, v: str):
        if not re.search(r"\d", v):
            raise ValueError("Password must contain at least one digit")

        if not re.search(r"[!@#$%^&*(),.?\":{}|<>_\-+=]", v):
            raise ValueError("Password must contain at least one special character")

        return v
class ErrorResponse(BaseModel):
    status_code: int
    error_type: str
    message: str
    details: Optional[Any] = None

class ValidationErrorDetail(BaseModel):
    field: str
    message: str
    code: str


class ProblemDetails(BaseModel):
    type: str = "https://example.com/problems/validation-error"
    title: str = "Validation Error"
    status: int = 422
    detail: str = "The request body failed validation."
    instance: str
    errors: Optional[List[ValidationErrorDetail]] = None