import uuid
from sqlalchemy import String, ForeignKey, Boolean, Integer, Text, Index
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.dialects.postgresql import UUID
from .base import BaseModel

class ProjectIssuePriority(BaseModel):
    __tablename__ = "project_issue_priorities"
    __table_args__ = (
        Index("ix_project_issue_priorities_project", "project_id"),
        Index("ix_project_issue_priorities_active", "project_id", "is_active"),
    )

    project_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("projects.id", ondelete="CASCADE"),
        nullable=False
    )
    
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    description: Mapped[str | None] = mapped_column(Text)
    level: Mapped[int] = mapped_column(Integer, nullable=False)  # Numeric level for sorting (1=lowest, 5=highest)
    color: Mapped[str | None] = mapped_column(String(20))
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    display_order: Mapped[int] = mapped_column(Integer, default=0, nullable=False)

    # Relationships
    project = relationship("Project", back_populates="issue_priorities")
    issues = relationship("Issue", back_populates="priority")
