from sqlalchemy.orm import Session

from app.models.users import User
from app.schemas.users import UserUpdate
from app.services.users_service import get_user_by_id


def get_profile(db: Session, user_id: int) -> User:
    return get_user_by_id(db, user_id)


def update_profile(db: Session, user_id: int, data: UserUpdate) -> User:
    user = get_user_by_id(db, user_id)
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(user, field, value)
    db.commit()
    db.refresh(user)
    return user