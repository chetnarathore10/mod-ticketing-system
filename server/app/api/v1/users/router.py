from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from typing import List

from app.deps.auth import get_current_user
from app.deps.db import get_db
from app.models.users import User
from app.schemas.user import UserListOut
from .controller import list_users

router = APIRouter()


@router.get("", response_model=List[UserListOut])
def get_users(
    q: str | None = Query(None, description="Search by name or email"),
    limit: int = Query(50, ge=1, le=100),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    List users with optional search. Authenticated users only.
    Used for assigning managers in admin project wizard and assignee selectors.
    """
    return list_users(db, search=q, limit=limit)
