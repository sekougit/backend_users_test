from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    APP_NAME: str = "User Service"
    DEBUG: bool = True

    DATABASE_URL: str = "postgresql://user:password@localhost:5432/user_service_db"

    SECRET_KEY: str = "change-me-in-prod"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60

    class Config:
        env_file = ".env"

settings = Settings()