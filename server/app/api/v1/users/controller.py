from sqlalchemy.orm import Session
from sqlalchemy import or_
from typing import List

from app.models.users import User
from app.schemas.user import UserListOut


def list_users(db: Session, search: str | None = None, limit: int = 50) -> List[UserListOut]:
    """
    List users, optionally filtered by search (name or email).
    Used by admin project wizard (ManagersStep) and assignee selectors.
    """
    query = db.query(User).order_by(User.name.asc())
    if search and search.strip():
        term = f"%{search.strip()}%"
        query = query.filter(
            or_(
                User.name.ilike(term),
                User.email.ilike(term),
            )
        )
    users = query.limit(limit).all()
    return [UserListOut(id=u.id, name=u.name, email=u.email) for u in users]
