from typing import Optional
from pydantic import BaseModel, ConfigDict


class BaseDTO(BaseModel):
    model_config = ConfigDict(from_attributes=True)

class GetDTO(BaseDTO):
    offset: Optional[int] = None
    limit: Optional[int] = None