from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.deps.auth import get_current_user
from app.deps.db import get_db
from app.models.users import User
from app.schemas.for_you import ForYouResponse
from app.api.v1.for_you.controller import get_for_you_data


router = APIRouter()

@router.get("", response_model=ForYouResponse)
def get_for_you(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Get aggregated data for the 'For You' page:
    - User's spaces (projects)
    - User's tasks (assigned issues)
    - Recent activity stream
    """
    return get_for_you_data(db, current_user.id)
