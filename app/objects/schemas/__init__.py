from .organization import *
from .operation import *
from .building import *


class HealthResponse(BaseResponse):
    status: str
    debug: bool


class ErrorResponse(BaseResponse):
    detail: str