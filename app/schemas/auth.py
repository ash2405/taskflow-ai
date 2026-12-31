from pydantic import BaseModel, EmailStr, Field

from app.schemas.common import ORMModelForbid, TimestampedRead


class LoginRequest(ORMModelForbid):
    email : EmailStr
    password:str = Field(
        min_length=4,
        max_length=120
    )

class RegisterRequest(LoginRequest):
    full_name:str = Field(
        min_length=2,
        max_length=120
    )

class RefreshToken(ORMModelForbid):
    refresh_token:str = Field(min_length=4)

class TokenPair(BaseModel):
    access_token:str
    refresh_token:str
    token_type:str="bearer"

class UserRead(TimestampedRead):
    email:EmailStr
    full_name:str
    is_active:bool