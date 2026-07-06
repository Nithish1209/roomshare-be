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
