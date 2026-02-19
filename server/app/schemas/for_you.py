from pydantic import BaseModel
from typing import List
from app.schemas.project import ProjectWithRole
from app.schemas.issue import IssueOut
from app.schemas.activity import ActivityLogOut

class ForYouResponse(BaseModel):
    spaces: List[ProjectWithRole]
    tasks: List[IssueOut]
    activity_stream: List[ActivityLogOut]
