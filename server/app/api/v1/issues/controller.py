from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.models.users import User
from app.models.issues import Issue
from app.models.project_issue_types import ProjectIssueType
from app.models.project_issue_statuses import ProjectIssueStatus
from app.models.project_issue_priorities import ProjectIssuePriority
from app.schemas.issue import IssueCreateRequest, IssueOut
from app.deps.permissions import check_project_access, check_project_member
from datetime import date


def create_issue(
    issue_data: IssueCreateRequest,
    current_user: User,
    db: Session
) -> Issue:
    """
    Create a new issue with comprehensive validation.
    
    Args:
        issue_data: Issue creation request data
        current_user: Authenticated user
        db: Database session
    
    Returns:
        Created Issue object
    
    Raises:
        HTTPException: 400/403/404 for validation/authorization errors
    """
    # 1. Verify project exists and user is a member (with contributor role or higher)
    # For now, we allow all project members to create issues (as per user requirement)
    membership = check_project_access(
        str(issue_data.project_id),
        current_user,
        db
    )
    
    # 2. Verify issue_type_id belongs to the specified project
    issue_type = db.query(ProjectIssueType).filter(
        ProjectIssueType.id == issue_data.issue_type_id,
        ProjectIssueType.project_id == issue_data.project_id,
        ProjectIssueType.is_active == True
    ).first()
    
    if not issue_type:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid issue type for this project or issue type is inactive"
        )
    
    # 3. Verify status_id belongs to the specified project
    issue_status = db.query(ProjectIssueStatus).filter(
        ProjectIssueStatus.id == issue_data.status_id,
        ProjectIssueStatus.project_id == issue_data.project_id,
        ProjectIssueStatus.is_active == True
    ).first()
    
    if not issue_status:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid issue status for this project or status is inactive"
        )
    
    # 4. Verify priority_id belongs to the specified project
    issue_priority = db.query(ProjectIssuePriority).filter(
        ProjectIssuePriority.id == issue_data.priority_id,
        ProjectIssuePriority.project_id == issue_data.project_id,
        ProjectIssuePriority.is_active == True
    ).first()
    
    if not issue_priority:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid issue priority for this project or priority is inactive"
        )
    
    # 5. If assignee_id provided, verify user is a project member
    if issue_data.assignee_id:
        is_member = check_project_member(
            str(issue_data.project_id),
            str(issue_data.assignee_id),
            db
        )
        
        if not is_member:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Assignee must be a member of the project"
            )
    
    # 6. Validate date logic (start_date <= due_date if both provided)
    if issue_data.start_date and issue_data.due_date:
        if issue_data.start_date > issue_data.due_date:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Start date cannot be after due date"
            )
    
    # 7. Get next issue number for this project
    max_issue_number = db.query(func.max(Issue.issue_number)).filter(
        Issue.project_id == str(issue_data.project_id)
    ).scalar()
    
    next_issue_number = (max_issue_number or 0) + 1
    
    # 8. Create the issue
    new_issue = Issue(
        project_id=str(issue_data.project_id),
        issue_number=next_issue_number,
        title=issue_data.title,
        description=issue_data.description,
        issue_type_id=str(issue_data.issue_type_id),
        priority_id=str(issue_data.priority_id),
        status_id=str(issue_data.status_id),
        assignee_id=str(issue_data.assignee_id) if issue_data.assignee_id else None,
        reporter_id=str(current_user.id),  # Set reporter to authenticated user
        start_date=issue_data.start_date,
        due_date=issue_data.due_date,
        extra_data=issue_data.extra_data or {}
    )
    
    db.add(new_issue)
    db.commit()
    db.refresh(new_issue)
    
    return new_issue


def update_issue(
    issue_id: str,
    update_data: dict,
    current_user: User,
    db: Session
) -> Issue:
    """
    Update an issue with validation.
    
    Args:
        issue_id: UUID of the issue to update
        update_data: Dictionary of fields to update
        current_user: Authenticated user
        db: Database session
    
    Returns:
        Updated Issue object
    
    Raises:
        HTTPException: 400/403/404 for validation/authorization errors
    """
    # Get the issue
    issue = db.query(Issue).filter(Issue.id == issue_id).first()
    
    if not issue:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Issue not found"
        )
    
    # Verify user is a member of the project
    membership = check_project_access(issue.project_id, current_user, db)
    
    # Authorization: allow if user is:
    # 1. Global Admin
    # 2. Project Manager or Lead
    # 3. Assignee
    # 4. Reporter
    is_admin = any(role.name == "admin" for role in current_user.roles)
    is_manager = membership.role in ["project_manager", "lead"]
    is_assignee = issue.assignee_id is not None and str(issue.assignee_id) == str(current_user.id)
    is_reporter = issue.reporter_id is not None and str(issue.reporter_id) == str(current_user.id)
    
    if not (is_admin or is_manager or is_assignee or is_reporter):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Insufficient permissions. Only the assignee, reporter, project managers, or admins can update this issue."
        )
    
    # Validate and update status_id if provided
    if 'status_id' in update_data:
        issue_status = db.query(ProjectIssueStatus).filter(
            ProjectIssueStatus.id == update_data['status_id'],
            ProjectIssueStatus.project_id == issue.project_id,
            ProjectIssueStatus.is_active == True
        ).first()
        
        if not issue_status:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Invalid issue status for this project or status is inactive"
            )
        
        issue.status_id = update_data['status_id']
    
    # Validate and update priority_id if provided
    if 'priority_id' in update_data:
        issue_priority = db.query(ProjectIssuePriority).filter(
            ProjectIssuePriority.id == update_data['priority_id'],
            ProjectIssuePriority.project_id == issue.project_id,
            ProjectIssuePriority.is_active == True
        ).first()
        
        if not issue_priority:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Invalid issue priority for this project or priority is inactive"
            )
        
        issue.priority_id = update_data['priority_id']
    
    # Validate and update issue_type_id if provided
    if 'issue_type_id' in update_data:
        issue_type = db.query(ProjectIssueType).filter(
            ProjectIssueType.id == update_data['issue_type_id'],
            ProjectIssueType.project_id == issue.project_id,
            ProjectIssueType.is_active == True
        ).first()
        
        if not issue_type:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Invalid issue type for this project or issue type is inactive"
            )
        
        issue.issue_type_id = update_data['issue_type_id']
    
    # Validate and update assignee_id if provided
    if 'assignee_id' in update_data:
        if update_data['assignee_id'] is not None:
            is_member = check_project_member(
                issue.project_id,
                str(update_data['assignee_id']),
                db
            )
            
            if not is_member:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Assignee must be a member of the project"
                )
        
        issue.assignee_id = update_data['assignee_id']
    
    # Update simple fields
    if 'title' in update_data:
        issue.title = update_data['title']
    
    if 'description' in update_data:
        issue.description = update_data['description']
    
    if 'start_date' in update_data:
        issue.start_date = update_data['start_date']
    
    if 'due_date' in update_data:
        issue.due_date = update_data['due_date']
    
    # Validate date logic if both dates are present
    if issue.start_date and issue.due_date:
        if issue.start_date > issue.due_date:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Start date cannot be after due date"
            )
    
    db.commit()
    db.refresh(issue)
    
    return issue


def complete_issue(issue_id: str, current_user: User, db: Session) -> Issue:
    """
    Mark an issue as complete by setting its status to the project's "done" status.
    Uses status category='done' or first status whose name contains 'done'.
    """
    issue = db.query(Issue).filter(Issue.id == issue_id).first()
    if not issue:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Issue not found"
        )
    membership = check_project_access(issue.project_id, current_user, db)
    is_admin = any(role.name == "admin" for role in current_user.roles)
    is_manager = membership.role in ["project_manager", "lead"]
    is_assignee = issue.assignee_id is not None and str(issue.assignee_id) == str(current_user.id)
    is_reporter = issue.reporter_id is not None and str(issue.reporter_id) == str(current_user.id)
    if not (is_admin or is_manager or is_assignee or is_reporter):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Insufficient permissions to update this issue."
        )
    # Find project's "done" status: prefer category='done', else name containing 'done'
    done_status = (
        db.query(ProjectIssueStatus)
        .filter(
            ProjectIssueStatus.project_id == issue.project_id,
            ProjectIssueStatus.is_active == True,
            ProjectIssueStatus.category == "done"
        )
        .order_by(ProjectIssueStatus.display_order)
        .first()
    )
    if not done_status:
        all_statuses = (
            db.query(ProjectIssueStatus)
            .filter(
                ProjectIssueStatus.project_id == issue.project_id,
                ProjectIssueStatus.is_active == True
            )
            .order_by(ProjectIssueStatus.display_order)
            .all()
        )
        for s in all_statuses:
            if s.name and "done" in s.name.lower():
                done_status = s
                break
        else:
            done_status = all_statuses[0] if all_statuses else None
    if not done_status:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="This project has no 'Done' status configured."
        )
    issue.status_id = done_status.id
    db.commit()
    db.refresh(issue)
    return issue
