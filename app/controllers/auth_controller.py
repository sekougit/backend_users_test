from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from app.schemas.users import UserLogin, UserCreate
from app.services import users_service, auth_service


def register(db: Session, user_data: UserCreate):
    return users_service.create_user(db, user_data)


def login(db: Session, credentials: UserLogin):
    user = users_service.get_user_by_email(db, credentials.email)
    if not user or not auth_service.verify_password(credentials.password, user.password_hash):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Identifiants invalides")

    token = auth_service.create_access_token({"sub": str(user.id), "type": user.type.value})
    return {"access_token": token, "token_type": "bearer"}