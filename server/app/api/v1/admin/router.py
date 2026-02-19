from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
import uuid
from datetime import timedelta
from fastapi.security import OAuth2PasswordRequestForm
from app.core import security
from app.core.config import settings

from app.deps.auth import get_current_user
from app.deps.db import get_db
from app.models.users import User
from app.schemas.project import ProjectCreate, ProjectOut, AdminProjectListItem
from .controller import create_project, get_all_projects_for_admin

router = APIRouter()

def check_admin_role(current_user: User = Depends(get_current_user)):
    """
    Dependency to check if the current user has the system-level 'admin' role.
    """
    is_admin = any(role.name == "admin" for role in current_user.roles)
    if not is_admin:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only system administrators can perform this action"
        )
    return current_user


@router.get("/projects", response_model=list[AdminProjectListItem])
def admin_list_projects(
    db: Session = Depends(get_db),
    admin_user: User = Depends(check_admin_role),
):
    """
    List all projects with member count, issue count, members, and stats.
    **Authorization**: System Admin only.
    """
    return get_all_projects_for_admin(db)


@router.post("/projects", response_model=ProjectOut, status_code=status.HTTP_201_CREATED)
def admin_create_project(
    project_in: ProjectCreate,
    db: Session = Depends(get_db),
    admin_user: User = Depends(check_admin_role)
):
    """
    Create a new project with custom configurations.
    Mandatory: At least one manager (Project or Product Manager).
    
    **Authorization**: System Admin only.
    """
    return create_project(db, project_in, admin_user.id)

@router.post("/login", response_model=dict)
def admin_login(db: Session = Depends(get_db), form_data: OAuth2PasswordRequestForm = Depends()):
    """
    OAuth2 compatible token login, get an access token for future requests.
    Checks if the user has 'admin' role.
    """
    user = db.query(User).filter(User.email == form_data.username).first()
    if not user or not security.verify_password(form_data.password, user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # Check if user has admin role
    is_admin = any(role.name == "admin" for role in user.roles)
    if not is_admin:
         raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="User does not have admin privileges",
        )

    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    return {
        "access_token": security.create_access_token(
            user.id, expires_delta=access_token_expires
        ),
        "token_type": "bearer",
    }
