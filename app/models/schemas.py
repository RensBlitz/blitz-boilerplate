from pydantic import BaseModel


class ApiResponse(BaseModel):
    """Standard API response wrapper"""
    message: str
    status: str
    data: dict | None = None


class HelloRequest(BaseModel):
    """Request model for hello endpoint"""
    name: str = "Guest"
