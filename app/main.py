from fastapi import FastAPI

from app.database import Base, engine
from app.routes import users, auth, profile
from app.middlewares.cors import add_cors_middleware
from app.middlewares.logging_middleware import LoggingMiddleware

Base.metadata.create_all(bind=engine)

app = FastAPI(title="User Service")

add_cors_middleware(app)
app.add_middleware(LoggingMiddleware)

app.include_router(users.router)
app.include_router(auth.router)
app.include_router(profile.router)


@app.get("/")
def root():
    return {"message": "User Service API is running"}