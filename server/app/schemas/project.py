from pydantic import BaseModel
import uuid
from datetime import datetime
from typing import Optional
from .activity import ActivityLogOut


# --- Create project (admin wizard) ---
class IssueTypeCreate(BaseModel):
    name: str
    icon: Optional[str] = None
    color: Optional[str] = None
    description: Optional[str] = None


class IssueStatusCreate(BaseModel):
    name: str
    category: Optional[str] = "todo"  # todo | in_progress | done | blocked
    color: Optional[str] = None
    description: Optional[str] = None


class IssuePriorityCreate(BaseModel):
    name: str
    level: Optional[int] = 1
    color: Optional[str] = None
    description: Optional[str] = None


class ProjectMemberCreate(BaseModel):
    user_id: uuid.UUID
    role: str  # project_manager | product_manager
    name: Optional[str] = None  # for display only


class ProjectCreate(BaseModel):
    name: str
    key: str
    description: Optional[str] = None
    issue_types: list[IssueTypeCreate]
    issue_statuses: list[IssueStatusCreate]
    issue_priorities: list[IssuePriorityCreate]
    members: list[ProjectMemberCreate]


# --- Project list/detail ---
class ProjectOut(BaseModel):
    id: uuid.UUID
    name: str
    key: str
    description: Optional[str] = None
    status: str
    created_by: uuid.UUID
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class ProjectWithRole(ProjectOut):
    role: str  # User's role in this project


class ProjectMemberOut(BaseModel):
    user_id: uuid.UUID
    name: str
    email: str
    role: str
    joined_at: datetime

    class Config:
        from_attributes = True


class ProjectStats(BaseModel):
    total_issues: int
    issues_by_status: dict[str, int]  # {"To Do": 5, "In Progress": 3, "Done": 2}
    issues_by_priority: dict[str, int]  # {"High": 4, "Medium": 3, "Low": 3}


class ProjectDetailOut(BaseModel):
    id: uuid.UUID
    name: str
    key: str
    description: Optional[str] = None
    status: str
    created_by: uuid.UUID
    creator_name: str
    created_at: datetime
    updated_at: datetime
    stats: ProjectStats
    members: list[ProjectMemberOut]
    recent_activity: list[ActivityLogOut]

    class Config:
        from_attributes = True


class AdminProjectListItem(BaseModel):
    """Project row for admin dashboard list (all projects with counts)."""
    id: uuid.UUID
    name: str
    key: str
    description: Optional[str] = None
    status: str
    created_at: datetime
    updated_at: datetime
    created_by: uuid.UUID
    member_count: int = 0
    total_issues: int = 0
    members: list[ProjectMemberOut] = []
    stats: Optional[ProjectStats] = None

    class Config:
        from_attributes = True
