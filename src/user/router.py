from fastapi import APIRouter, Depends, status, Request, BackgroundTasks
from sqlalchemy.orm import Session
from src.user.dtos import UserScheme, UserResponseScheme, LoginScheme, ForgotPasswordScheme, ResetPasswordScheme
from src.utils.db import get_db
from src.user.controller import is_authenticated
from fastapi.security import OAuth2PasswordRequestForm
from src.user import controller
from src.user.models import UserModel

user_router = APIRouter(prefix="/user")

@user_router.post("/register", status_code=status.HTTP_201_CREATED, response_model=UserResponseScheme)
async def register_user(user: UserScheme, bg_tasks: BackgroundTasks, db: Session = Depends(get_db)):
    return await controller.register(user, db, bg_tasks)

@user_router.post("/login", status_code=status.HTTP_200_OK)
def login_user(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    return controller.login(form_data.username, form_data.password, db)

@user_router.get("/is-auth", status_code=status.HTTP_200_OK, response_model=UserResponseScheme)
def is_authenticated_user(current_user: UserModel = Depends(is_authenticated)):
    return current_user

@user_router.post("/forgot-password")
def forgot_password_user(
    body: ForgotPasswordScheme,
    bg_tasks: BackgroundTasks,
    db: Session = Depends(get_db)
):

    return controller.forgot_password(
        body.email,
        db,
        bg_tasks
    )

@user_router.post("/reset-password")
def reset_password_user(
    body: ResetPasswordScheme,
    db: Session = Depends(get_db)
):

    return controller.reset_password(
        body.token,
        body.new_password,
        db
    )