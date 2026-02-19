from sqlalchemy.orm import Session
from sqlalchemy import select, func
from typing import List
import uuid
from fastapi import HTTPException

from app.models.projects import Project
from app.models.project_members import ProjectMember
from app.models.issues import Issue
from app.models.project_issue_statuses import ProjectIssueStatus
from app.models.project_issue_priorities import ProjectIssuePriority
from app.models.issue_activity_logs import IssueActivityLog
from app.models.users import User
from app.schemas.project import ProjectWithRole, ProjectDetailOut, ProjectStats, ProjectMemberOut
from app.schemas.activity import ActivityLogOut

def get_user_projects(db: Session, user_id: uuid.UUID) -> List[ProjectWithRole]:
    """
    Get all projects where the user is a member.
    Returns projects with the user's role.
    """
    # Query projects joined with project_members
    query = (
        select(Project, ProjectMember.role)
        .join(ProjectMember, Project.id == ProjectMember.project_id)
        .where(ProjectMember.user_id == user_id)
        .order_by(Project.created_at.desc())
    )
    
    results = db.execute(query).all()
    
    # Convert to ProjectWithRole schema
    projects_with_roles = []
    for project, role in results:
        project_dict = {
            "id": project.id,
            "name": project.name,
            "key": project.key,
            "description": project.description,
            "status": project.status,
            "created_at": project.created_at,
            "updated_at": project.updated_at,
            "created_by": project.created_by,
            "role": role
        }
        projects_with_roles.append(ProjectWithRole(**project_dict))
    
    return projects_with_roles


def get_project_details(db: Session, project_id: uuid.UUID, user_id: uuid.UUID) -> ProjectDetailOut:
    """
    Get detailed information about a specific project.
    Includes project info, statistics, members, and recent activity.
    """
    # Check if project exists and user has access
    membership_query = (
        select(ProjectMember)
        .where(ProjectMember.project_id == project_id)
        .where(ProjectMember.user_id == user_id)
    )
    membership = db.execute(membership_query).scalar_one_or_none()
    
    if not membership:
        raise HTTPException(status_code=404, detail="Project not found or access denied")
    
    # Get project details
    project = db.execute(
        select(Project).where(Project.id == project_id)
    ).scalar_one_or_none()
    
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    
    # Get creator name
    creator = db.execute(
        select(User).where(User.id == project.created_by)
    ).scalar_one_or_none()
    creator_name = creator.name if creator else "Unknown"
    
    # Calculate statistics
    # Total issues
    total_issues = db.execute(
        select(func.count(Issue.id)).where(Issue.project_id == project_id)
    ).scalar() or 0
    
    # Issues by status
    status_counts = db.execute(
        select(ProjectIssueStatus.name, func.count(Issue.id))
        .join(Issue, Issue.status_id == ProjectIssueStatus.id)
        .where(Issue.project_id == project_id)
        .group_by(ProjectIssueStatus.name)
    ).all()
    issues_by_status = {status: count for status, count in status_counts}
    
    # Issues by priority
    priority_counts = db.execute(
        select(ProjectIssuePriority.name, func.count(Issue.id))
        .join(Issue, Issue.priority_id == ProjectIssuePriority.id)
        .where(Issue.project_id == project_id)
        .group_by(ProjectIssuePriority.name)
    ).all()
    issues_by_priority = {priority: count for priority, count in priority_counts}
    
    stats = ProjectStats(
        total_issues=total_issues,
        issues_by_status=issues_by_status,
        issues_by_priority=issues_by_priority
    )
    
    # Get project members
    members_query = (
        select(User, ProjectMember.role, ProjectMember.joined_at)
        .join(ProjectMember, User.id == ProjectMember.user_id)
        .where(ProjectMember.project_id == project_id)
        .order_by(ProjectMember.joined_at.asc())
    )
    members_results = db.execute(members_query).all()
    
    members = [
        ProjectMemberOut(
            user_id=user.id,
            name=user.name,
            email=user.email,
            role=role,
            joined_at=joined_at
        )
        for user, role, joined_at in members_results
    ]
    
    # Get recent activity (last 20 activities)
    activity_query = (
        select(IssueActivityLog, User.name)
        .join(Issue, IssueActivityLog.issue_id == Issue.id)
        .join(User, IssueActivityLog.changed_by == User.id)
        .where(Issue.project_id == project_id)
        .order_by(IssueActivityLog.created_at.desc())
        .limit(20)
    )
    activity_results = db.execute(activity_query).all()
    
    recent_activity = [
        ActivityLogOut(
            id=log.id,
            issue_id=log.issue_id,
            action=log.action,
            old_value=log.old_value,
            new_value=log.new_value,
            changed_by=log.changed_by,
            changed_by_name=name,
            created_at=log.created_at
        )
        for log, name in activity_results
    ]
    
    return ProjectDetailOut(
        id=project.id,
        name=project.name,
        key=project.key,
        description=project.description,
        status=project.status,
        created_by=project.created_by,
        creator_name=creator_name,
        created_at=project.created_at,
        updated_at=project.updated_at,
        stats=stats,
        members=members,
        recent_activity=recent_activity
    )