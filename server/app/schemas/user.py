from pydantic import BaseModel
import uuid


class UserListOut(BaseModel):
    """User list item for search/assignee pickers."""
    id: uuid.UUID
    name: str
    email: str

    class Config:
        from_attributes = True
