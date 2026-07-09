from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.users import UserOut, UserUpdate
from app.controllers import profile_controller
# À remplacer par ta vraie dépendance d'authentification (ex: get_current_user)
from app.middlewares.auth_dependency import get_current_user_id

router = APIRouter(prefix="/profile", tags=["Profile"])


@router.get("/", response_model=UserOut)
def get_profile(user_id: int = Depends(get_current_user_id), db: Session = Depends(get_db)):
    return profile_controller.get_my_profile(db, user_id)


@router.put("/", response_model=UserOut)
def update_profile(
    data: UserUpdate,
    user_id: int = Depends(get_current_user_id),
    db: Session = Depends(get_db),
):
    return profile_controller.update_my_profile(db, user_id, data)