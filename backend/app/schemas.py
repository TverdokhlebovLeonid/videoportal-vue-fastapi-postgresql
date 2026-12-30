from typing import Literal
from uuid import UUID

from pydantic import BaseModel, ConfigDict, EmailStr, Field

from videoportal_core.enums import UserLanguage, UserRole

class ORMModel(BaseModel):
    model_config = ConfigDict(from_attributes=True)


class LoginRequest(BaseModel):
    username: str
    password: str


class RegisterRequest(BaseModel):
    username: str = Field(min_length=3, max_length=150)
    email: EmailStr | Literal[""] = ""
    password: str = Field(min_length=8, max_length=128)


class AccessTokenResponse(BaseModel):
    access: str


class UserOut(ORMModel):
    id: UUID
    username: str
    email: str
    role: UserRole
    language: UserLanguage
    is_active: bool


class UserUpdate(BaseModel):
    username: str | None = Field(default=None, min_length=3, max_length=150)
    language: UserLanguage | None = None
    email: EmailStr | Literal[""] | None = None


class PasswordChange(BaseModel):
    current_password: str
    new_password: str = Field(min_length=8, max_length=128)




class HealthOut(BaseModel):
    status: str
    database: str
