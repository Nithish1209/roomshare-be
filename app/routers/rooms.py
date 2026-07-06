from fastapi import APIRouter, HTTPException, status

from app.schemas import RoomCreate, RoomResponse

router = APIRouter(prefix="/rooms", tags=["rooms"])

_rooms: dict[int, RoomResponse] = {}
_next_id = 1


@router.get("", response_model=list[RoomResponse])
def list_rooms() -> list[RoomResponse]:
    return list(_rooms.values())


@router.get("/{room_id}", response_model=RoomResponse)
def get_room(room_id: int) -> RoomResponse:
    room = _rooms.get(room_id)
    if room is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Room {room_id} not found",
        )
    return room


@router.post("", response_model=RoomResponse, status_code=status.HTTP_201_CREATED)
def create_room(payload: RoomCreate) -> RoomResponse:
    global _next_id

    room = RoomResponse(id=_next_id, **payload.model_dump())
    _rooms[_next_id] = room
    _next_id += 1
    return room
