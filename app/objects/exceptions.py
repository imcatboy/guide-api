from typing import Any, List, Optional


class DomainException(Exception): ...


class ObjectNotFoundException(DomainException):

    def __init__(
        self, object_name: str, object_ids: Optional[List[int]] = None, **data: Any
    ):
        self.object_name = object_name
        self.object_ids = object_ids
        self.data = data

        if data:
            super().__init__(
                f"{object_name} with data {', '.join([f'{key}: {value}' for key, value in data.items()])} not found"
            )
        elif object_ids:
            super().__init__(
                f"{object_name} with id(s) {', '.join(map(str, object_ids))} not found"
            )
        else:
            super().__init__(f"{object_name} not found")


class ObjectAlreadyExistsException(DomainException):

    def __init__(self, object_name: str, **data: Any):
        self.object_name = object_name
        self.data = data
        super().__init__(
            f"{object_name} with data {', '.join([f'{key}: {value}' for key, value in data.items()])} already exists"
        )


class TooManyObjectsFoundException(DomainException):

    def __init__(self, object_name: str, **data: Any):
        self.object_name = object_name
        self.data = data
        super().__init__(
            f"{object_name} with data {', '.join([f'{key}: {value}' for key, value in data.items()])} has too many objects found"
        )


class LevelExceededException(DomainException):

    def __init__(self, level: int, max_level: int) -> None:
        self.level = level
        self.max_level = max_level
        super().__init__(f"Level {level} exceeds a maximum of {max_level}")