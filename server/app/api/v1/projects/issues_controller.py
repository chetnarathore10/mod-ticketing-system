from sqlalchemy.orm import Session
from sqlalchemy import select, or_
from typing import List, Optional
import uuid

from app.models.issues import Issue
from app.models.project_issue_types import ProjectIssueType
from app.models.project_issue_statuses import ProjectIssueStatus
from app.models.project_issue_priorities import ProjectIssuePriority
from app.models.users import User
from app.models.projects import Project
from app.schemas.issue import IssueOut, IssueTypeOut, IssueStatusOut, IssuePriorityOut, UserBasic


def get_project_issues(
    db: Session,
    project_id: uuid.UUID,
    status_id: Optional[uuid.UUID] = None,
    priority_id: Optional[uuid.UUID] = None,
    issue_type_id: Optional[uuid.UUID] = None,
    assignee_id: Optional[uuid.UUID] = None,
    search: Optional[str] = None
) -> List[IssueOut]:
    """
    Get all issues for a project with optional filtering.
    """
    # Base query with joins
    query = (
        select(Issue)
        .where(Issue.project_id == str(project_id))
        .order_by(Issue.created_at.asc())
    )
    
    # Apply filters
    if status_id:
        query = query.where(Issue.status_id == str(status_id))
    
    if priority_id:
        query = query.where(Issue.priority_id == str(priority_id))
    
    if issue_type_id:
        query = query.where(Issue.issue_type_id == str(issue_type_id))
    
    if assignee_id:
        query = query.where(Issue.assignee_id == str(assignee_id))
    
    if search:
        search_pattern = f"%{search}%"
        query = query.where(
            or_(
                Issue.title.ilike(search_pattern),
                Issue.description.ilike(search_pattern)
            )
        )
    
    issues = db.execute(query).scalars().all()
    
    # Convert to IssueOut schema
    result = []
    for issue in issues:
        # Get project key for issue display
        project = db.execute(
            select(Project).where(Project.id == issue.project_id)
        ).scalar_one()
        
        issue_out = IssueOut(
            id=issue.id,
            project_id=issue.project_id,
            title=issue.title,
            description=issue.description,
            issue_type=IssueTypeOut(
                id=issue.issue_type.id,
                name=issue.issue_type.name,
                icon=issue.issue_type.icon
            ),
            priority=IssuePriorityOut(
                id=issue.priority.id,
                name=issue.priority.name,
                level=issue.priority.level
            ),
            status=IssueStatusOut(
                id=issue.status.id,
                name=issue.status.name,
                color=issue.status.color
            ),
            assignee=UserBasic(
                id=issue.assignee.id,
                name=issue.assignee.name,
                email=issue.assignee.email
            ) if issue.assignee else None,
            reporter=UserBasic(
                id=issue.reporter.id,
                name=issue.reporter.name,
                email=issue.reporter.email
            ),
            issue_number=issue.issue_number,
            start_date=issue.start_date,
            due_date=issue.due_date,
            created_at=issue.created_at,
            updated_at=issue.updated_at
        )
        result.append(issue_out)
    
    return result
