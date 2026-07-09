from sqlalchemy.orm import Session

from app.schemas.users import UserCreate, UserUpdate
from app.services import users_service


def list_users(db: Session):
    return users_service.get_all_users(db)


def get_user(db: Session, user_id: int):
    return users_service.get_user_by_id(db, user_id)


def create_user(db: Session, user_data: UserCreate):
    return users_service.create_user(db, user_data)


def update_user(db: Session, user_id: int, user_data: UserUpdate):
    return users_service.update_user(db, user_id, user_data)


def delete_user(db: Session, user_id: int):
    return users_service.delete_user(db, user_id)