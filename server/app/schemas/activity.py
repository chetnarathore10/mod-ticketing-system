from pydantic import BaseModel
from datetime import datetime
from typing import Optional
import uuid

class ActivityLogOut(BaseModel):
    id: uuid.UUID
    issue_id: uuid.UUID
    action: str
    old_value: Optional[str] = None
    new_value: Optional[str] = None
    changed_by: uuid.UUID
    changed_by_name: str  # Denormalized for convenience
    created_at: datetime

    class Config:
        from_attributes = True
