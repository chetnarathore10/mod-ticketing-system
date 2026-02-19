from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.deps.db import get_db
from app.deps.auth import get_current_user
from app.models.users import User
from app.schemas.issue import IssueCreateRequest, IssueUpdateRequest, IssueOut
from app.api.v1.issues.controller import create_issue, update_issue, complete_issue
from app.api.v1.projects.issues_controller import get_project_issues

router = APIRouter()


@router.post("", response_model=IssueOut, status_code=status.HTTP_201_CREATED)
def create_new_issue(
    issue_data: IssueCreateRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Create a new issue.
    
    **Authorization**: User must be a member of the project.
    
    **Validation**:
    - Project must exist and user must be a member
    - Issue type, status, and priority must belong to the project
    - Assignee (if provided) must be a project member
    - Start date must be before or equal to due date (if both provided)
    
    **Returns**: Created issue with full details
    """
    issue = create_issue(issue_data, current_user, db)
    return issue


@router.patch("/{issue_id}", response_model=IssueOut)
def update_existing_issue(
    issue_id: str,
    issue_data: IssueUpdateRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Update an existing issue.
    
    **Authorization**: User must be a member of the project.
    
    **Validation**:
    - Issue must exist
    - User must be a project member
    - Issue type, status, and priority (if provided) must belong to the project
    - Assignee (if provided) must be a project member
    - Start date must be before or equal to due date (if both provided)
    
    **Returns**: Updated issue with full details
    """
    # Convert Pydantic model to dict, excluding unset fields
    update_data = issue_data.model_dump(exclude_unset=True)
    
    # Convert UUID objects to strings for the controller
    if 'status_id' in update_data:
        update_data['status_id'] = str(update_data['status_id'])
    if 'priority_id' in update_data:
        update_data['priority_id'] = str(update_data['priority_id'])
    if 'issue_type_id' in update_data:
        update_data['issue_type_id'] = str(update_data['issue_type_id'])
    if 'assignee_id' in update_data and update_data['assignee_id'] is not None:
        update_data['assignee_id'] = str(update_data['assignee_id'])
    
    updated_issue = update_issue(issue_id, update_data, current_user, db)
    return updated_issue


@router.patch("/{issue_id}/complete", response_model=IssueOut)
def complete_issue_endpoint(
    issue_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Mark an issue as complete (set status to project's Done).
    **Authorization**: Assignee, reporter, project managers, or admins.
    """
    return complete_issue(issue_id, current_user, db)
