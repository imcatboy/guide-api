from pydantic import BaseModel, ConfigDict
from datetime import datetime


class BaseRequest(BaseModel):
    model_config = ConfigDict(from_attributes=True)


class BaseResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)


class EntityResponse(BaseModel):
    id: int
    created_at: datetime
    updated_at: datetime