import logging
import uvicorn

from fastapi.middleware.cors import CORSMiddleware
from fastapi import Depends, FastAPI

from app.api import UOWHTTPContextMiddleware, api_router
from app.objects import exceptions, schemas
from app.core.openapi import API_METADATA
from app.dependencies import verify_token
from app.api.extension_handlers import (
    domain_exception_handler,
    generic_exception_handler,
    level_exceeded_exception_handler,
    object_already_exists_exception_handler,
    object_not_found_exception_handler,
    too_many_objects_found_exception_handler,
)
from app.containers import Container
from app.core.config import settings


logger = logging.getLogger(__name__)

container = Container()
container.wire(
    packages=["app.api"]
)

app = FastAPI(
    docs_url="/api/docs",
    redoc_url="/api/redoc",
    openapi_url="/api/openapi.json",
    dependencies=[Depends(verify_token)],
    **API_METADATA
)

app.add_middleware(UOWHTTPContextMiddleware)
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_headers=settings.CORS_HEADERS,
    allow_methods=["*"],
    allow_credentials=True,
)

app.include_router(api_router)
app.add_exception_handler(Exception, generic_exception_handler)
app.add_exception_handler(exceptions.DomainException, domain_exception_handler)
app.add_exception_handler(exceptions.ObjectNotFoundException, object_not_found_exception_handler)
app.add_exception_handler(exceptions.ObjectAlreadyExistsException, object_already_exists_exception_handler)
app.add_exception_handler(exceptions.TooManyObjectsFoundException, too_many_objects_found_exception_handler)
app.add_exception_handler(exceptions.LevelExceededException, level_exceeded_exception_handler)


@app.get("/health", response_model=schemas.HealthResponse)
async def health_check():
    return {"status": "OK", "debug": settings.DEBUG}


if __name__ == "__main__":
    uvicorn.run(
        app="app.main:app",
        host=settings.PROJECT_HOST,
        port=settings.PROJECT_PORT,
        log_config=f"log.ini",
    )