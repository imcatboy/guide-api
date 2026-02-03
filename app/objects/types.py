from pydantic import AfterValidator, BeforeValidator, StringConstraints, confloat, conint
from typing import Annotated, Any, Tuple
from geoalchemy2.shape import to_shape
from geoalchemy2 import WKBElement


def transform_coordinates(element: Any) -> Tuple[float, float]:
    if not isinstance(element, WKBElement):
        raise ValueError("Invalid coordinates")

    point = to_shape(element)
    return (point.x, point.y)


Coordinates = Annotated[
    Tuple[float, float],
    BeforeValidator(transform_coordinates),
]

String255 = Annotated[str, StringConstraints(max_length=255)]

UInt = Annotated[int, conint(ge=0)]

ULong = Annotated[float, confloat(ge=0)]

PhoneNumber = Annotated[str, StringConstraints(max_length=20)]

Limit = Annotated[int, conint(ge=0, le=100)]