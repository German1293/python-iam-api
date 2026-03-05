from pydantic import BaseModel
from typing import List, Optional


class UserResponse(BaseModel):
    message: str


class UserListItem(BaseModel):
    id: Optional[str] = None
    name: str
    email: str


class UserListResponse(BaseModel):
    users: List[UserListItem]