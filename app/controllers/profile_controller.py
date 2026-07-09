from sqlalchemy.orm import Session

from app.schemas.users import UserUpdate
from app.services import profile_service


def get_my_profile(db: Session, user_id: int):
    return profile_service.get_profile(db, user_id)


def update_my_profile(db: Session, user_id: int, data: UserUpdate):
    return profile_service.update_profile(db, user_id, data)