# FastAPI Boilerplate

A clean, production-ready FastAPI project with modular routers and best practices.

## Project Structure

```
.
├── app/
│   ├── __init__.py
│   ├── main.py                 # Application entry point
│   ├── routers/                 # Route handlers (one file per router)
│   │   ├── __init__.py
│   │   └── hello_router.py
│   ├── models/                  # Pydantic schemas
│   │   ├── __init__.py
│   │   └── schemas.py
│   └── services/                # Business logic (one file per service)
│       ├── __init__.py
│       └── hello_service.py
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation

```bash
pip install -r requirements.txt
```

## Running the Application

```bash
uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`

## Usage

### Example Request

```bash
curl http://localhost:8000/api/hello?name=World
```

Response:
```json
{
  "message": "Hello, World!",
  "status": "success",
  "data": {
    "message": "Hello, World!",
    "timestamp": null
  }
}
```
