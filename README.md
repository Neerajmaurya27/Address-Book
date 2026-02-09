# Address Book API - FastAPI Assignment

## Overview
A minimal Address Book API built with FastAPI and SQLite. It supports creating,
updating, deleting, and retrieving addresses with coordinates, plus a nearby
search by distance.

## Requirements
- Python 3.10+
- pip

## Quick Start
1. Create and activate a virtual environment (recommended).
2. Install dependencies:
```bash
pip install -r requirements.txt
```
3. Run the server:
```bash
uvicorn app.main:app --reload
```
4. Open the interactive API docs:
```
http://127.0.0.1:8000/docs
```

## API Endpoints
- `GET /` Health check
- `POST /addresses` Create an address
- `GET /addresses` List all addresses
- `PUT /addresses/{address_id}` Update an address (partial updates supported)
- `DELETE /addresses/{address_id}` Delete an address
- `GET /addresses/nearby?lat=...&lon=...&distance=...` Nearby search

## Data Model
`Address` fields:
- `name` (string, min length 2)
- `street` (string)
- `city` (string)
- `latitude` (float)
- `longitude` (float)

## Examples
Create:
```bash
curl -X POST http://127.0.0.1:8000/addresses ^
  -H "Content-Type: application/json" ^
  -d "{\"name\":\"Alice\",\"street\":\"1 Main St\",\"city\":\"Boston\",\"latitude\":42.3611,\"longitude\":-71.0571}"
```

Update:
```bash
curl -X PUT http://127.0.0.1:8000/addresses/1 ^
  -H "Content-Type: application/json" ^
  -d "{\"city\":\"Cambridge\"}"
```

Nearby (distance in kilometers):
```bash
curl "http://127.0.0.1:8000/addresses/nearby?lat=42.3611&lon=-71.0571&distance=5"
```

## Notes
- The SQLite database file is `addresses.db` and is created automatically.
- Distance calculations use the Haversine formula with Earth radius in km.
