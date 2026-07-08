from fastapi import FastAPI

from app.routers import rooms, users

app = FastAPI(
    title="RoomShare API",
    description="Basic backend API for room listings",
    version="0.1.0",
)

app.include_router(rooms.router)
app.include_router(users.router)


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok"}
