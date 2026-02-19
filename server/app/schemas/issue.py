from pydantic import BaseModel, Field
from datetime import datetime, date
from typing import Optional, Dict, Any
import uuid

class IssueTypeOut(BaseModel):
    id: uuid.UUID
    name: str
    icon: Optional[str] = None
    color: Optional[str] = None

    class Config:
        from_attributes = True

class IssuePriorityOut(BaseModel):
    id: uuid.UUID
    name: str
    level: int
    color: Optional[str] = None

    class Config:
        from_attributes = True

class IssueStatusOut(BaseModel):
    id: uuid.UUID
    name: str
    color: Optional[str] = None

    class Config:
        from_attributes = True

class UserBasic(BaseModel):
    id: uuid.UUID
    name: str
    email: str

    class Config:
        from_attributes = True

class IssueCreateRequest(BaseModel):
    project_id: uuid.UUID
    title: str = Field(..., min_length=1, max_length=255)
    description: Optional[str] = None
    issue_type_id: uuid.UUID
    priority_id: uuid.UUID
    status_id: uuid.UUID
    assignee_id: Optional[uuid.UUID] = None
    start_date: Optional[date] = None
    due_date: Optional[date] = None
    extra_data: Optional[Dict[str, Any]] = None

class IssueUpdateRequest(BaseModel):
    """Schema for updating an issue - all fields are optional"""
    title: Optional[str] = Field(None, min_length=1, max_length=255)
    description: Optional[str] = None
    issue_type_id: Optional[uuid.UUID] = None
    priority_id: Optional[uuid.UUID] = None
    status_id: Optional[uuid.UUID] = None
    assignee_id: Optional[uuid.UUID] = None
    start_date: Optional[date] = None
    due_date: Optional[date] = None

class IssueOut(BaseModel):
    id: uuid.UUID
    project_id: uuid.UUID
    issue_number: int
    title: str
    description: Optional[str] = None
    issue_type: IssueTypeOut
    priority: IssuePriorityOut
    status: IssueStatusOut
    assignee: Optional[UserBasic] = None
    reporter: UserBasic
    start_date: Optional[date] = None
    due_date: Optional[date] = None
    extra_data: Optional[Dict[str, Any]] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
