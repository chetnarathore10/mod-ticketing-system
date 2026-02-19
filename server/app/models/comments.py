from sqlalchemy import Text, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .base import BaseModel

class Comment(BaseModel):
    __tablename__ = "comments"

    issue_id: Mapped[str] = mapped_column(
        ForeignKey("issues.id", ondelete="CASCADE"),
        nullable=False
    )
    user_id: Mapped[str] = mapped_column(
        ForeignKey("users.id", ondelete="RESTRICT"),
        nullable=False
    )

    content: Mapped[str] = mapped_column(Text, nullable=False)

    issue = relationship("Issue", back_populates="comments")
    user = relationship("User", back_populates="comments")
