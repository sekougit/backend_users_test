from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.users import UserOut, UserCreate, UserUpdate
from app.controllers import users_controller

router = APIRouter(prefix="/users", tags=["Users"])


@router.get("/", response_model=list[UserOut])
def list_users(db: Session = Depends(get_db)):
    return users_controller.list_users(db)


@router.get("/{user_id}", response_model=UserOut)
def get_user(user_id: int, db: Session = Depends(get_db)):
    return users_controller.get_user(db, user_id)


@router.post("/", response_model=UserOut, status_code=201)
def create_user(user_data: UserCreate, db: Session = Depends(get_db)):
    return users_controller.create_user(db, user_data)


@router.put("/{user_id}", response_model=UserOut)
def update_user(user_id: int, user_data: UserUpdate, db: Session = Depends(get_db)):
    return users_controller.update_user(db, user_id, user_data)


@router.delete("/{user_id}")
def delete_user(user_id: int, db: Session = Depends(get_db)):
    return users_controller.delete_user(db, user_id)