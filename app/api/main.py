from fastapi import APIRouter
from app.api.routes import get_response

api_router = APIRouter()
api_router.include_router(get_response.router)