from fastapi import APIRouter, Query

from app.models import ApiResponse
from app.services import HelloService

router = APIRouter(prefix="/api", tags=["hello"])
service = HelloService()


@router.get("/hello", response_model=ApiResponse)
def hello(name: str = Query(default="World", description="Name to greet")) -> ApiResponse:
    greeting = service.generate_greeting(name)
    return ApiResponse(message=greeting["message"], status="success", data=greeting)
