from sqlalchemy.orm import Session, joinedload
from sqlalchemy import select
import uuid

from app.models.issues import Issue
from app.models.issue_activity_logs import IssueActivityLog
from app.models.users import User
from app.schemas.for_you import ForYouResponse
from app.schemas.issue import IssueOut, IssueTypeOut, IssuePriorityOut, IssueStatusOut, UserBasic
from app.schemas.activity import ActivityLogOut
from app.api.v1.projects.controller import get_user_projects

def get_for_you_data(db: Session, user_id: uuid.UUID) -> ForYouResponse:
    """
    Get aggregated data for the 'For You' page.
    """
    # Get user's spaces
    spaces = get_user_projects(db, user_id)
    
    # Get user's assigned tasks (issues) with eager loading
    issues_query = (
        select(Issue)
        .options(
            joinedload(Issue.issue_type),
            joinedload(Issue.priority),
            joinedload(Issue.status),
            joinedload(Issue.assignee),
            joinedload(Issue.reporter)
        )
        .where(Issue.assignee_id == str(user_id))
        .order_by(Issue.updated_at.desc())
        .limit(20)
    )
    issues = db.execute(issues_query).unique().scalars().all()
    
    # Convert issues to IssueOut schema
    tasks = []
    for issue in issues:
        issue_out = IssueOut(
            id=issue.id,
            project_id=issue.project_id,
            title=issue.title,
            description=issue.description,
            issue_type=IssueTypeOut(
                id=issue.issue_type.id,
                name=issue.issue_type.name,
                icon=issue.issue_type.icon,
                color=issue.issue_type.color
            ),
            priority=IssuePriorityOut(
                id=issue.priority.id,
                name=issue.priority.name,
                level=issue.priority.level,
                color=issue.priority.color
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
            created_at=issue.created_at,
            updated_at=issue.updated_at
        )
        tasks.append(issue_out)
    
    # Get recent activity stream from projects user is involved in
    # Get all project IDs user is a member of
    project_ids = [str(space.id) for space in spaces]
    
    if project_ids:
        activity_query = (
            select(IssueActivityLog, User.name)
            .join(User, IssueActivityLog.changed_by == User.id)
            .join(Issue, IssueActivityLog.issue_id == Issue.id)
            .where(Issue.project_id.in_(project_ids))
            .order_by(IssueActivityLog.created_at.desc())
            .limit(50)
        )
        
        activity_results = db.execute(activity_query).all()
        
        activity_stream = []
        for activity, changed_by_name in activity_results:
            activity_out = ActivityLogOut(
                id=activity.id,
                issue_id=activity.issue_id,
                action=activity.action,
                old_value=activity.old_value,
                new_value=activity.new_value,
                changed_by=activity.changed_by,
                changed_by_name=changed_by_name,
                created_at=activity.created_at
            )
            activity_stream.append(activity_out)
    else:
        activity_stream = []
    
    return ForYouResponse(
        spaces=spaces,
        tasks=tasks,
        activity_stream=activity_stream
    )
