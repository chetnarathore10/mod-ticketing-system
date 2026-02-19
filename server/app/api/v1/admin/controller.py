from sqlalchemy.orm import Session
from sqlalchemy import select, func
from fastapi import HTTPException, status
import uuid
import logging
from typing import List
from collections import defaultdict

logger = logging.getLogger(__name__)

from app.models.projects import Project
from app.models.project_members import ProjectMember
from app.models.project_issue_types import ProjectIssueType
from app.models.project_issue_statuses import ProjectIssueStatus
from app.models.project_issue_priorities import ProjectIssuePriority
from app.models.issues import Issue
from app.models.users import User
from app.schemas.project import ProjectCreate, AdminProjectListItem, ProjectMemberOut, ProjectStats

def _ensure_uuid(value):
    """Normalize to uuid.UUID so DBAPI result set types match (avoid sentinel mismatch)."""
    if value is None:
        return None
    if isinstance(value, uuid.UUID):
        return value
    return uuid.UUID(str(value))


def create_project(db: Session, project_in: ProjectCreate, creator_id: uuid.UUID):
    """
    Implementation of project creation with nested configurations.
    """
    creator_id = _ensure_uuid(creator_id)
    # 1. Validate at least one manager
    allowed_manager_roles = ["project_manager", "product_manager"]
    has_manager = any(m.role in allowed_manager_roles for m in project_in.members)
    
    if not has_manager:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="At least one Project Manager or Product Manager must be assigned"
        )

    # 2. Check if key already exists
    existing_project = db.query(Project).filter(Project.key == project_in.key.upper()).first()
    if existing_project:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Project with key '{project_in.key}' already exists"
        )

    try:
        # 3. Create Project
        new_project = Project(
            id=uuid.uuid4(),
            name=project_in.name,
            key=project_in.key.upper(),
            description=project_in.description,
            created_by=creator_id,
            status="active"
        )
        db.add(new_project)
        db.flush()

        # 4. Create Issue Types
        for idx, it in enumerate(project_in.issue_types):
            issue_type = ProjectIssueType(
                id=uuid.uuid4(),
                project_id=new_project.id,
                name=it.name,
                icon=it.icon,
                color=it.color,
                description=it.description,
                display_order=idx,
                is_active=True
            )
            db.add(issue_type)

        # 5. Create Issue Statuses
        for idx, s in enumerate(project_in.issue_statuses):
            issue_status = ProjectIssueStatus(
                id=uuid.uuid4(),
                project_id=new_project.id,
                name=s.name,
                category=(s.category or "todo"),
                color=s.color,
                description=s.description,
                display_order=idx,
                is_active=True
            )
            db.add(issue_status)

        # 6. Create Issue Priorities
        for idx, p in enumerate(project_in.issue_priorities):
            issue_priority = ProjectIssuePriority(
                id=uuid.uuid4(),
                project_id=new_project.id,
                name=p.name,
                level=p.level if p.level is not None else 1,
                color=p.color,
                description=p.description,
                display_order=idx,
                is_active=True
            )
            db.add(issue_priority)

        # 7. Create Memberships (pass UUID; psycopg2.register_uuid() in database.py ensures result set matches)
        creator_membership = ProjectMember(
            project_id=new_project.id,
            user_id=creator_id,
            role="admin"
        )
        db.add(creator_membership)

        added_users = {creator_id}
        for m in project_in.members:
            muid = _ensure_uuid(m.user_id)
            if muid not in added_users:
                membership = ProjectMember(
                    project_id=new_project.id,
                    user_id=muid,
                    role=m.role
                )
                db.add(membership)
                added_users.add(muid)

        db.commit()
        db.refresh(new_project)
        return new_project

    except Exception as e:
        db.rollback()
        logger.exception("Create project failed: %s", e)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to create project: {str(e)}"
        )


def get_all_projects_for_admin(db: Session) -> List[AdminProjectListItem]:
    """
    Return all projects with member_count, total_issues, members, and stats.
    For admin dashboard only (caller must enforce admin role).
    """
    projects = db.execute(
        select(Project).order_by(Project.created_at.desc())
    ).scalars().all()

    if not projects:
        return []

    project_ids = [p.id for p in projects]

    # Member counts per project
    member_counts = db.execute(
        select(ProjectMember.project_id, func.count(ProjectMember.user_id))
        .where(ProjectMember.project_id.in_(project_ids))
        .group_by(ProjectMember.project_id)
    ).all()
    count_by_project = {str(pid): c for pid, c in member_counts}

    # Issue counts per project
    issue_counts = db.execute(
        select(Issue.project_id, func.count(Issue.id))
        .where(Issue.project_id.in_(project_ids))
        .group_by(Issue.project_id)
    ).all()
    issues_by_project = {str(pid): c for pid, c in issue_counts}

    # Members per project (User + role + joined_at)
    members_query = (
        select(ProjectMember.project_id, User.id, User.name, User.email, ProjectMember.role, ProjectMember.joined_at)
        .join(User, User.id == ProjectMember.user_id)
        .where(ProjectMember.project_id.in_(project_ids))
        .order_by(ProjectMember.joined_at.asc())
    )
    members_rows = db.execute(members_query).all()
    members_by_project = defaultdict(list)
    for project_id, user_id, name, email, role, joined_at in members_rows:
        members_by_project[str(project_id)].append(
            ProjectMemberOut(user_id=user_id, name=name, email=email, role=role, joined_at=joined_at)
        )

    # Stats per project (total_issues already have; issues_by_status, issues_by_priority)
    status_counts_query = (
        select(Issue.project_id, ProjectIssueStatus.name, func.count(Issue.id))
        .join(ProjectIssueStatus, Issue.status_id == ProjectIssueStatus.id)
        .where(Issue.project_id.in_(project_ids))
        .group_by(Issue.project_id, ProjectIssueStatus.name)
    )
    status_rows = db.execute(status_counts_query).all()
    status_by_project = defaultdict(dict)
    for project_id, status_name, count in status_rows:
        status_by_project[str(project_id)][status_name] = count

    priority_counts_query = (
        select(Issue.project_id, ProjectIssuePriority.name, func.count(Issue.id))
        .join(ProjectIssuePriority, Issue.priority_id == ProjectIssuePriority.id)
        .where(Issue.project_id.in_(project_ids))
        .group_by(Issue.project_id, ProjectIssuePriority.name)
    )
    priority_rows = db.execute(priority_counts_query).all()
    priority_by_project = defaultdict(dict)
    for project_id, priority_name, count in priority_rows:
        priority_by_project[str(project_id)][priority_name] = count

    result = []
    for p in projects:
        pid_str = str(p.id)
        total_issues = issues_by_project.get(pid_str, 0)
        result.append(AdminProjectListItem(
            id=p.id,
            name=p.name,
            key=p.key,
            description=p.description,
            status=p.status,
            created_at=p.created_at,
            updated_at=p.updated_at,
            created_by=p.created_by,
            member_count=count_by_project.get(pid_str, 0),
            total_issues=total_issues,
            members=members_by_project.get(pid_str, []),
            stats=ProjectStats(
                total_issues=total_issues,
                issues_by_status=status_by_project.get(pid_str, {}),
                issues_by_priority=priority_by_project.get(pid_str, {}),
            ),
        ))
    return result
