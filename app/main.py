from fastapi import FastAPI
from .database import Base, engine
from .models import User
from . import auth

app = FastAPI(title="Auth Service")

Base.metadata.create_all(bind=engine)

app.include_router(auth.router)

@app.get("/")
def root():
    return {"message": "Auth service running"}
