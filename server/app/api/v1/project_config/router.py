from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from pydantic import BaseModel
import uuid
from app.deps.db import get_db
from app.deps.auth import get_current_user
from app.deps.permissions import check_project_access
from app.models.users import User
from app.models.project_issue_types import ProjectIssueType
from app.models.project_issue_statuses import ProjectIssueStatus
from app.models.project_issue_priorities import ProjectIssuePriority
from app.models.project_members import ProjectMember
from app.schemas.project_config import (
    ProjectIssueTypeOut,
    ProjectIssueStatusOut,
    ProjectIssuePriorityOut
)

# Simple user schema for assignable users
class AssignableUserOut(BaseModel):
    id: uuid.UUID
    name: str
    email: str
    
    class Config:
        from_attributes = True

router = APIRouter()


@router.get("/{project_id}/issue-types", response_model=List[ProjectIssueTypeOut])
def get_project_issue_types(
    project_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Get all active issue types for a project.
    
    **Authorization**: User must be a project member.
    """
    # Verify user has access to project
    check_project_access(project_id, current_user, db)
    
    # Fetch active issue types
    issue_types = db.query(ProjectIssueType).filter(
        ProjectIssueType.project_id == project_id,
        ProjectIssueType.is_active == True
    ).order_by(ProjectIssueType.display_order, ProjectIssueType.name).all()
    
    return issue_types


@router.get("/{project_id}/statuses", response_model=List[ProjectIssueStatusOut])
def get_project_issue_statuses(
    project_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Get all active issue statuses for a project.
    
    **Authorization**: User must be a project member.
    """
    # Verify user has access to project
    check_project_access(project_id, current_user, db)
    
    # Fetch active issue statuses
    issue_statuses = db.query(ProjectIssueStatus).filter(
        ProjectIssueStatus.project_id == project_id,
        ProjectIssueStatus.is_active == True
    ).order_by(ProjectIssueStatus.display_order, ProjectIssueStatus.name).all()
    
    return issue_statuses


@router.get("/{project_id}/priorities", response_model=List[ProjectIssuePriorityOut])
def get_project_issue_priorities(
    project_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Get all active issue priorities for a project.
    
    **Authorization**: User must be a project member.
    """
    # Verify user has access to project
    check_project_access(project_id, current_user, db)
    
    # Fetch active issue priorities
    issue_priorities = db.query(ProjectIssuePriority).filter(
        ProjectIssuePriority.project_id == project_id,
        ProjectIssuePriority.is_active == True
    ).order_by(ProjectIssuePriority.level, ProjectIssuePriority.display_order).all()
    
    return issue_priorities


@router.get("/{project_id}/assignable-users", response_model=List[AssignableUserOut])
def get_assignable_users(
    project_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Get all users who are members of the project (assignable users).
    
    **Authorization**: User must be a project member.
    """
    # Verify user has access to project
    check_project_access(project_id, current_user, db)
    
    # Fetch all project members
    members = db.query(User).join(
        ProjectMember,
        ProjectMember.user_id == User.id
    ).filter(
        ProjectMember.project_id == project_id
    ).all()
    
    return members
