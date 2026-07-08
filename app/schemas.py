from __future__ import annotations

from typing import Optional
import uuid

from pydantic import BaseModel, Field


class RoomCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=200)
    description: str = Field(default="", max_length=2000)
    price_per_month: float = Field(..., gt=0)
    location: str = Field(..., min_length=1, max_length=200)


class RoomResponse(BaseModel):
    id: int
    title: str
    description: str
    price_per_month: float
    location: str


class UserCreate(BaseModel):
    first_name: str = Field(..., min_length=1, max_length=100)
    last_name: str = Field(..., min_length=1, max_length=100)
    email: str = Field(..., max_length=255)
    phone: str = Field(..., max_length=20)
    password: str = Field(..., min_length=6)
    gender: str = Field(..., max_length=20)
    age: Optional[int] = None
    occupation: Optional[str] = None
    company: Optional[str] = None
    college: Optional[str] = None
    profile_image: Optional[str] = None
    bio: Optional[str] = None


class UserUpdate(BaseModel):
    first_name: Optional[str] = Field(None, max_length=100)
    last_name: Optional[str] = Field(None, max_length=100)
    email: Optional[str] = Field(None, max_length=255)
    phone: Optional[str] = Field(None, max_length=20)
    password: Optional[str] = Field(None, min_length=6)
    gender: Optional[str] = Field(None, max_length=20)
    age: Optional[int] = None
    occupation: Optional[str] = None
    company: Optional[str] = None
    college: Optional[str] = None
    profile_image: Optional[str] = None
    bio: Optional[str] = None


class UserResponse(BaseModel):
    id: uuid.UUID
    first_name: str
    last_name: str
    email: str
    phone: str
    gender: str
    age: Optional[int] = None
    occupation: Optional[str] = None
    company: Optional[str] = None
    college: Optional[str] = None
    profile_image: Optional[str] = None
    bio: Optional[str] = None
    is_verified: bool = False

    class Config:
        json_encoders = {uuid.UUID: lambda u: str(u)}
