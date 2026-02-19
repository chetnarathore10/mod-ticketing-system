import uuid
from sqlalchemy import String, Text, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.dialects.postgresql import UUID
from .base import BaseModel

class Project(BaseModel):
    __tablename__ = "projects"

    name: Mapped[str] = mapped_column(String(255), nullable=False)
    key: Mapped[str] = mapped_column(String(10), unique=True, nullable=False)  # e.g., "PROJ", "MOBILE"
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    status: Mapped[str] = mapped_column(String(50), default="active")

    created_by: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("users.id", ondelete="RESTRICT"),
        nullable=False
    )

    creator = relationship("User", back_populates="created_projects")

    issues = relationship(
        "Issue",
        back_populates="project",
        cascade="all, delete-orphan"
    )

    members = relationship(
        "ProjectMember",
        cascade="all, delete-orphan"
    )

    # Project-scoped issue configurations
    issue_types = relationship(
        "ProjectIssueType",
        back_populates="project",
        cascade="all, delete-orphan"
    )
    
    issue_statuses = relationship(
        "ProjectIssueStatus",
        back_populates="project",
        cascade="all, delete-orphan"
    )
    
    issue_priorities = relationship(
        "ProjectIssuePriority",
        back_populates="project",
        cascade="all, delete-orphan"
    )
