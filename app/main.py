"""App Main"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routes import user_routes, auth_routes
from app.database.db import Base, engine

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(user_routes.router,prefix="/user",tags=["user"]) #user routes
app.include_router(auth_routes.router,prefix="/auth",tags=["auth"]) #auth routes

origins= [
    "*"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins= origins,
    allow_credentials= True,
    allow_methods=["GET","POST"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    """read_root

    Returns:
        json: test message
    """
    return {"message":"Testing..."}