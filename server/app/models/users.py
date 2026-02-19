from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .base import BaseModel

class User(BaseModel):
    __tablename__ = "users"

    name: Mapped[str] = mapped_column(String(100), nullable=False)
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True, nullable=False)
    password_hash: Mapped[str] = mapped_column(String(255), nullable=False)

    roles = relationship("Role", secondary="user_roles", back_populates="users")

    created_projects = relationship(
        "Project",
        back_populates="creator"
    )

    assigned_issues = relationship(
        "Issue",
        foreign_keys="Issue.assignee_id",
        back_populates="assignee"
    )

    reported_issues = relationship(
        "Issue",
        foreign_keys="Issue.reporter_id",
        back_populates="reporter"
    )

    comments = relationship("Comment", back_populates="user")
    activity_logs = relationship("IssueActivityLog", back_populates="changed_by_user")
