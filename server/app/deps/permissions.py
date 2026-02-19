from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from typing import Optional
from app.models.users import User
from app.models.projects import Project
from app.models.project_members import ProjectMember


def check_project_access(
    project_id: str,
    user: User,
    db: Session,
    required_role: Optional[str] = None
) -> ProjectMember:
    """
    Verify user has access to project.
    
    Args:
        project_id: Project UUID
        user: Authenticated user
        db: Database session
        required_role: Optional role requirement ('viewer', 'contributor', 'manager')
    
    Returns:
        ProjectMember object if authorized
    
    Raises:
        HTTPException: 403 if user not a member, 404 if project doesn't exist
    """
    # Check if project exists
    project = db.query(Project).filter(Project.id == project_id).first()
    if not project:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found"
        )
    
    # Check if user is a member
    membership = db.query(ProjectMember).filter(
        ProjectMember.project_id == project_id,
        ProjectMember.user_id == user.id
    ).first()
    
    if not membership:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You do not have access to this project"
        )
    
    # Check role if required
    if required_role:
        role_hierarchy = {
            'viewer': 1,
            'contributor': 2,
            'manager': 3
        }
        
        user_role_level = role_hierarchy.get(membership.role, 0)
        required_role_level = role_hierarchy.get(required_role, 999)
        
        if user_role_level < required_role_level:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"You need '{required_role}' role or higher to perform this action"
            )
    
    return membership


def check_project_member(
    project_id: str,
    user_id: str,
    db: Session
) -> bool:
    """
    Check if a user is a member of a project.
    
    Args:
        project_id: Project UUID
        user_id: User UUID
        db: Database session
    
    Returns:
        True if user is a member, False otherwise
    """
    membership = db.query(ProjectMember).filter(
        ProjectMember.project_id == project_id,
        ProjectMember.user_id == user_id
    ).first()
    
    return membership is not None


def get_user_accessible_projects(user: User, db: Session) -> list[str]:
    """
    Get list of project IDs the user has access to.
    
    Args:
        user: Authenticated user
        db: Database session
    
    Returns:
        List of project UUIDs
    """
    memberships = db.query(ProjectMember.project_id).filter(
        ProjectMember.user_id == user.id
    ).all()
    
    return [str(m.project_id) for m in memberships]
