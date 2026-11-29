from datetime import datetime
from pydantic import BaseModel, Field


class UserBase(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    interests: list[str] = Field(default_factory=list)
    learning_goals: list[str] = Field(default_factory=list)


class UserCreate(UserBase):
    pass


class UserResponse(UserBase):
    id: int
    created_at: datetime


class UserUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=100)
    interests: list[str] | None = None
    learning_goals: list[str] | None = None

