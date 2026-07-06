# RoomShare Backend

Basic FastAPI backend for room listings.

## Setup

```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS / Linux
source .venv/bin/activate

pip install -r requirements.txt
```

## Run

```bash
uvicorn app.main:app --reload
```

The API will be available at `http://127.0.0.1:8000`.

Interactive docs: `http://127.0.0.1:8000/docs`

## Endpoints

| Method | Path | Description |
|--------|------|-------------|
| GET | `/health` | Health check |
| GET | `/rooms` | List all rooms |
| GET | `/rooms/{id}` | Get a room by ID |
| POST | `/rooms` | Create a room |

### Example: create a room

```bash
curl -X POST http://127.0.0.1:8000/rooms \
  -H "Content-Type: application/json" \
  -d "{\"title\":\"Sunny studio\",\"description\":\"Near campus\",\"price_per_month\":650,\"location\":\"Downtown\"}"
```
