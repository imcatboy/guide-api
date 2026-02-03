from fastapi import APIRouter

from .context_middleware import UOWHTTPContextMiddleware
from .v1 import v1_rounter


api_router = APIRouter(prefix="/api")
api_router.include_router(v1_rounter)