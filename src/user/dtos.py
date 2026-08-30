from pydantic import BaseModel

class UserScheme(BaseModel):
    name : str
    username : str
    hash_password : str
    email : str

class UserResponseScheme(BaseModel):
    id: int
    name : str
    username : str
    email : str

class LoginScheme(BaseModel):
    username : str
    hash_password : str

class ForgotPasswordScheme(BaseModel):
    email: str

class ResetPasswordScheme(BaseModel):
    token: str
    new_password: str
    