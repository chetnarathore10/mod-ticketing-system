from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from typing import List, Optional
import uuid

from app.deps.auth import get_current_user
from app.deps.db import get_db
from app.deps.permissions import check_project_access
from app.models.users import User
from app.schemas.project import ProjectWithRole, ProjectDetailOut
from app.schemas.issue import IssueOut
from .controller import get_user_projects, get_project_details
from .issues_controller import get_project_issues


router = APIRouter()

@router.get("/accessible", response_model=List[ProjectWithRole])
def get_accessible_projects(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Get all projects accessible to the current user (projects where user is a member).
    Returns projects with the user's role in each project.
    
    **Authorization**: Authenticated user.
    """
    return get_user_projects(db, current_user.id)


@router.get("/my-spaces", response_model=List[ProjectWithRole])
def get_my_spaces(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Get all projects where the current user is a member.
    Returns projects with the user's role in each project.
    """
    return get_user_projects(db, current_user.id)


@router.get("/{project_id}", response_model=ProjectDetailOut)
def get_project_detail(
    project_id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get detailed information about a specific project."""
    return get_project_details(db, project_id, current_user.id)


@router.get("/{project_id}/issues", response_model=List[IssueOut])
def get_issues_for_project(
    project_id: uuid.UUID,
    status_id: Optional[uuid.UUID] = Query(None, description="Filter by status ID"),
    priority_id: Optional[uuid.UUID] = Query(None, description="Filter by priority ID"),
    issue_type_id: Optional[uuid.UUID] = Query(None, description="Filter by issue type ID"),
    assignee_id: Optional[uuid.UUID] = Query(None, description="Filter by assignee ID"),
    search: Optional[str] = Query(None, description="Search in title and description"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Get all issues for a project with optional filtering.
    
    **Authorization**: User must be a project member.
    **Filters**: status, priority, type, assignee, search
    """
    # Check user has access to project
    check_project_access(str(project_id), current_user, db)
    
    return get_project_issues(
        db=db,
        project_id=project_id,
        status_id=status_id,
        priority_id=priority_id,
        issue_type_id=issue_type_id,
        assignee_id=assignee_id,
        search=search
    )
