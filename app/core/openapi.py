from typing import Dict, List, Type, TypedDict

from app.objects import schemas


class EndpointMetadata(TypedDict):
    summary: str
    description: str
    tags: List[str]


class TagMetadata(TypedDict):
    name: str
    description: str


class ResponseMetadata(TypedDict):
    description: str
    model: Type[schemas.BaseResponse]


class ApiMetadata(TypedDict):
    title: str
    summary: str
    description: str
    version: str
    openapi_tags: List[TagMetadata]
    responses: Dict[int, ResponseMetadata]


TAGS_METADATA: List[TagMetadata] = [
    {
        "name": "Buildings",
        "description": "Interaction with the buildings of organizations"
    },
    {
        "name": "Operations",
        "description": "Interaction with the operations of organizations"
    },
    {
        "name": "Organizations",
        "description": "Interaction with organizations"
    }
]

COMMON_RESPONSES: Dict[int, ResponseMetadata] = {
    500: {
        "description": "Unexpected server error",
        "model": schemas.ErrorResponse
    },
    400: {
        "description": "Logical error with request data",
        "model": schemas.ErrorResponse
    },
    404: {
        "description": "Object not found",
        "model": schemas.ErrorResponse
    },
    409: {
        "description": "Logical error with data objects",
        "model": schemas.ErrorResponse
    }
}


API_METADATA: ApiMetadata = {
    "title": "Guide API",
    "summary": "API for the Guide of organizations",
    "description": "Guide of organizations and their buildings and operations",
    "version": "1.0.0",
    "openapi_tags": TAGS_METADATA,
    "responses": COMMON_RESPONSES
}



ENDPOINTS_METADATA: Dict[str, EndpointMetadata] = {
    "create_organization": {
        "summary": "Create a new organization",
        "description": "Create a new organization with the given name and parent organization ID",
        "tags": ["Organizations"]
    },
    "update_organization": {
        "summary": "Update an organization by ID",
        "description": "Update an organization by ID with the given name and parent organization ID",
        "tags": ["Organizations"]
    },
    "delete_organization": {
        "summary": "Delete an organization by ID",
        "description": "Delete an organization by ID",
        "tags": ["Organizations"]
    },
    "get_organizations": {
        "summary": "Get organizations",
        "description": "Get organizations with the given filters",
        "tags": ["Organizations"]
    },
    "get_organization": {
        "summary": "Get an organization by ID",
        "description": "Get an organization by ID",
        "tags": ["Organizations"]
    },
    "create_building": {
        "summary": "Create a new building",
        "description": "Create a new building with the given name and parent building ID",
        "tags": ["Buildings"]
    },
    "update_building": {
        "summary": "Update a building by ID",
        "description": "Update a building by ID with the given name and parent building ID",
        "tags": ["Buildings"]
    },
    "delete_building": {
        "summary": "Delete a building by ID",
        "description": "Delete a building by ID",
        "tags": ["Buildings"]
    },
    "get_buildings": {
        "summary": "Get buildings",
        "description": "Get buildings with the given filters",
        "tags": ["Buildings"]
    },
    "get_building": {
        "summary": "Get a building by ID",
        "description": "Get a building by ID",
        "tags": ["Buildings"]
    },
    "get_near_buildings": {
        "summary": "Get near buildings",
        "description": "Get near buildings with the given coordinates and radius",
        "tags": ["Buildings"]
    },
    "get_near_organizations": {
        "summary": "Get near organizations",
        "description": "Get near organizations with the given coordinates and radius",
        "tags": ["Organizations", "Buildings"]
    },
    "create_operation": {
        "summary": "Create a new operation",
        "description": "Create a new operation with the given name and parent operation ID",
        "tags": ["Operations"]
    },
    "update_operation": {
        "summary": "Update an operation by ID",
        "description": "Update an operation by ID with the given name and parent operation ID",
        "tags": ["Operations"]
    },
    "delete_operation": {
        "summary": "Delete an operation by ID",
        "description": "Delete an operation by ID",
        "tags": ["Operations"]
    },
    "get_operation": {
        "summary": "Get an operation by ID",
        "description": "Get an operation by ID",
        "tags": ["Operations"]
    },
    "get_organizations_from_children": {
        "summary": "Get organizations from children",
        "description": "Get organizations from children with the given operation ID",
        "tags": ["Organizations", "Operations"]
    },
}