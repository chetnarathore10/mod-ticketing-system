from sqlalchemy import String, ForeignKey, Text, Index, Date, Integer, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.dialects.postgresql import JSONB
from datetime import date
from .base import BaseModel

class Issue(BaseModel):
    __tablename__ = "issues"
    __table_args__ = (
        Index("ix_issues_project_status", "project_id", "status_id"),
        Index("ix_issues_assignee", "assignee_id"),
        Index("ix_issues_reporter", "reporter_id"),
        Index("ix_issues_project_number", "project_id", "issue_number"),
        UniqueConstraint("project_id", "issue_number", name="uq_project_issue_number"),
    )

    project_id: Mapped[str] = mapped_column(
        ForeignKey("projects.id", ondelete="RESTRICT"),
        nullable=False
    )
    
    issue_number: Mapped[int] = mapped_column(Integer, nullable=False)  # Auto-incremented per project

    title: Mapped[str] = mapped_column(String(255), nullable=False)
    description: Mapped[str | None] = mapped_column(Text)

    issue_type_id: Mapped[str] = mapped_column(
        ForeignKey("project_issue_types.id", ondelete="RESTRICT"),
        nullable=False
    )
    priority_id: Mapped[str] = mapped_column(
        ForeignKey("project_issue_priorities.id", ondelete="RESTRICT"),
        nullable=False
    )
    status_id: Mapped[str] = mapped_column(
        ForeignKey("project_issue_statuses.id", ondelete="RESTRICT"),
        nullable=False
    )

    assignee_id: Mapped[str | None] = mapped_column(
        ForeignKey("users.id", ondelete="SET NULL")
    )
    reporter_id: Mapped[str] = mapped_column(
        ForeignKey("users.id", ondelete="RESTRICT"),
        nullable=False
    )

    # New fields
    start_date: Mapped[date | None] = mapped_column(Date, nullable=True)
    due_date: Mapped[date | None] = mapped_column(Date, nullable=True)
    extra_data: Mapped[dict | None] = mapped_column(JSONB, nullable=True, default=lambda: {})



    project = relationship("Project", back_populates="issues")

    issue_type = relationship("ProjectIssueType", back_populates="issues")
    priority = relationship("ProjectIssuePriority", back_populates="issues")
    status = relationship("ProjectIssueStatus", back_populates="issues")

    assignee = relationship(
        "User",
        foreign_keys=[assignee_id],
        back_populates="assigned_issues"
    )

    reporter = relationship(
        "User",
        foreign_keys=[reporter_id],
        back_populates="reported_issues"
    )

    comments = relationship(
        "Comment",
        back_populates="issue",
        cascade="all, delete-orphan",
        passive_deletes=True
    )

    activity_logs = relationship(
        "IssueActivityLog",
        back_populates="issue",
        cascade="all, delete-orphan",
        passive_deletes=True
    )
