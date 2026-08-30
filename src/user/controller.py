from src.user.dtos import UserScheme, LoginScheme
from sqlalchemy.orm import Session
from src.user.models import UserModel
from fastapi import BackgroundTasks, HTTPException, status, Request, Depends
from fastapi.security import OAuth2PasswordBearer
from src.utils.db import get_db
from pwdlib import PasswordHash
from src.utils.settings import settings
import jwt
from datetime import datetime, timedelta
from jwt.exceptions import InvalidTokenError
from src.utils.mail import send_email, send_password_reset_email

password_hasher = PasswordHash.recommended()

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/user/login")

def get_password_hash(password: str) -> str:
    return password_hasher.hash(password)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return password_hasher.verify(plain_password, hashed_password)

async def register(body: UserScheme, db: Session, bg_tasks: BackgroundTasks):

    is_user = db.query(UserModel).filter(UserModel.username == body.username).first()
    if is_user:
        raise HTTPException(status_code=400, detail="User already exists!")
    
    is_email = db.query(UserModel).filter(UserModel.email == body.email).first()
    if is_email:
        raise HTTPException(status_code=400, detail="Email already exists!")

    hash_password = get_password_hash(body.hash_password)

    new_user = UserModel(
        name=body.name,
        username=body.username,
        hash_password=hash_password,
        email=body.email
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    bg_tasks.add_task(send_email, [new_user.email])

    return new_user

def login(username: str, password: str, db: Session):

    user = db.query(UserModel).filter(
        UserModel.username == username
    ).first()

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User does not exist!"
        )

    if not verify_password(password, user.hash_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect password!"
        )

    exp_time = datetime.now() + timedelta(
        minutes=settings.EXP_TIME
    )

    token = jwt.encode(
        {
            "_id": user.id,
            "exp": exp_time.timestamp()
        },
        settings.SECRET_KEY,
        algorithm=settings.ALGORITHM
    )

    return {
        "access_token": token,
        "token_type": "bearer"
    }

def is_authenticated(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    try:
        data = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        user_id = data.get("_id")

        if not user_id:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="You are unauthorised")

        user = db.query(UserModel).filter(UserModel.id == user_id).first()
        if not user:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="You are unauthorised")

        return user
    except InvalidTokenError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="You are unauthorised")

def forgot_password(
    email: str,
    db: Session,
    bg_tasks: BackgroundTasks
):

    user = db.query(UserModel).filter(
        UserModel.email == email
    ).first()

    if not user:
        return {
            "message": "If the email exists, a password reset link has been sent."
        }

    exp_time = datetime.now() + timedelta(minutes=15)

    reset_token = jwt.encode(
        {
            "_id": user.id,
            "purpose": "password_reset",
            "exp": exp_time.timestamp()
        },
        settings.SECRET_KEY,
        algorithm=settings.ALGORITHM
    )

    reset_link = (
        f"http://localhost:8501/?reset_token={reset_token}"
    )

    bg_tasks.add_task(
        send_password_reset_email,
        user.email,
        reset_link
    )

    return {
        "message": "If the email exists, a password reset link has been sent."
    }

def reset_password(
    token: str,
    new_password: str,
    db: Session
):

    try:
        data = jwt.decode(
            token,
            settings.SECRET_KEY,
            algorithms=[settings.ALGORITHM]
        )

        # Make sure this is a password-reset token
        if data.get("purpose") != "password_reset":
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid reset token"
            )

        user_id = data.get("_id")

        if not user_id:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid reset token"
            )

        user = db.query(UserModel).filter(
            UserModel.id == user_id
        ).first()

        if not user:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid reset token"
            )

        # Hash the new password
        user.hash_password = get_password_hash(new_password)

        db.commit()
        db.refresh(user)

        return {
            "message": "Password reset successfully"
        }

    except InvalidTokenError:

        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired reset token"
        )

# def is_authenticated(request: Request, db: Session):
#     try:
#         token = request.headers.get("authorization")
#         if not token:
#             raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="You are unauthorised")
#         token = token.split(" ")[-1]
#         data = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
#         user_id = data.get("_id")

#         user = db.query(UserModel).filter(UserModel.id == user_id).first()
#         if not user:
#             raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="You are unauthorised")

#         return user
#     except InvalidTokenError:
#         raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="You are unauthorised")