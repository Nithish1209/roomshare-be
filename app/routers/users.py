from __future__ import annotations

import hashlib
import uuid
from typing import Optional

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app import models
from app.schemas import UserCreate, UserResponse, UserUpdate

router = APIRouter(prefix="/users", tags=["users"])


def _hash_password(password: str) -> str:
    return hashlib.sha256(password.encode()).hexdigest()


@router.post("", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def create_user(payload: UserCreate, db: Session = Depends(get_db)) -> UserResponse:
    # check existing email
    existing = db.query(models.User).filter(models.User.email == payload.email).first()
    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered",
        )

    password_hash = _hash_password(payload.password)

    user = models.User(
        first_name=payload.first_name,
        last_name=payload.last_name,
        email=payload.email,
        phone=payload.phone,
        password_hash=password_hash,
        gender=payload.gender,
        age=payload.age,
        occupation=payload.occupation,
        company=payload.company,
        college=payload.college,
        profile_image=payload.profile_image,
        bio=payload.bio,
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    return UserResponse(
        id=user.id,
        first_name=user.first_name,
        last_name=user.last_name,
        email=user.email,
        phone=user.phone,
        gender=user.gender,
        age=user.age,
        occupation=user.occupation,
        company=user.company,
        college=user.college,
        profile_image=user.profile_image,
        bio=user.bio,
        is_verified=user.is_verified,
    )


@router.put("/{user_id}", response_model=UserResponse)
def update_user(
    user_id: uuid.UUID, payload: UserUpdate, db: Session = Depends(get_db)
) -> UserResponse:
    user: Optional[models.User] = db.get(models.User, user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="User not found"
        )

    # apply updates for provided fields
    data = payload.model_dump()
    for key, value in data.items():
        if value is None:
            continue
        if key == "password":
            setattr(user, "password_hash", _hash_password(value))
        else:
            setattr(user, key, value)

    db.add(user)
    db.commit()
    db.refresh(user)

    return UserResponse(
        id=user.id,
        first_name=user.first_name,
        last_name=user.last_name,
        email=user.email,
        phone=user.phone,
        gender=user.gender,
        age=user.age,
        occupation=user.occupation,
        company=user.company,
        college=user.college,
        profile_image=user.profile_image,
        bio=user.bio,
        is_verified=user.is_verified,
    )
