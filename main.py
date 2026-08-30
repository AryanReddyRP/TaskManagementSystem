from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from src.utils.db import Base, engine
from src.tasks.router import task_router
from src.user.router import user_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="This is my Task Manager Application")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://your-frontend-name.onrender.com"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(task_router)
app.include_router(user_router)
