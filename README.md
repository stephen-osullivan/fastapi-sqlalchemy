# FastAPI + SQLAlchemy

A RESTful API for user management built with FastAPI and SQLAlchemy, following best practices for project structure and testing.

## Features

- ✅ **FastAPI** - Modern, fast web framework
- ✅ **SQLAlchemy 2.0** - Modern ORM with type hints
- ✅ **Pydantic V2** - Data validation with `from_attributes`
- ✅ **Clean Architecture** - Separated concerns (routes, schemas, CRUD, database)
- ✅ **RESTful API** - Proper HTTP methods and status codes
- ✅ **Comprehensive Testing** - 98% test coverage with pytest
- ✅ **Type Hints** - Full type annotation support

## Project Structure

```
fastapi-sqlalchemy/
├── main.py              # FastAPI app entry point
├── database.py          # Database configuration and models
├── schemas.py           # Pydantic schemas for validation
├── crud.py              # Database operations
├── routers/
│   ├── __init__.py
│   └── users.py         # User endpoints
├── tests/
│   ├── __init__.py
│   └── test_users.py    # API tests
├── pyproject.toml       # Project dependencies
└── README.md
```

## Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd fastapi-sqlalchemy
   ```

2. **Install dependencies using uv** (or pip)
   ```bash
   uv sync
   ```

3. **Install dev dependencies** (for testing)
   ```bash
   uv sync --extra dev
   ```

## Running the Application

### Development Server

```bash
uv run fastapi dev main.py
```

The API will be available at `http://localhost:8000`

- **Interactive API docs**: http://localhost:8000/docs
- **Alternative docs**: http://localhost:8000/redoc

### Production Server

```bash
uv run uvicorn main:app --host 0.0.0.0 --port 8000
```

## API Endpoints

### Root Endpoints

- `GET /` - Welcome message
- `GET /health` - Health check

### User Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/users/` | Get all users (with pagination) |
| `GET` | `/users/{user_id}` | Get user by ID |
| `POST` | `/users/` | Create a new user |
| `PATCH` | `/users/{user_id}` | Update user (partial) |
| `DELETE` | `/users/{user_id}` | Delete user |

### Example Usage

**Create a user:**
```bash
curl -X POST "http://localhost:8000/users/" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "John Doe",
    "email": "john@example.com",
    "role": "developer"
  }'
```

**Get all users:**
```bash
curl "http://localhost:8000/users/"
```

**Update a user (partial):**
```bash
curl -X PATCH "http://localhost:8000/users/1" \
  -H "Content-Type: application/json" \
  -d '{"role": "senior developer"}'
```

## Testing

### Run all tests

```bash
uv run pytest
```

### Run with verbose output

```bash
uv run pytest -v
```

### Run with coverage report

```bash
uv run pytest --cov=. --cov-report=term-missing
```

### Run specific test class

```bash
uv run pytest tests/test_users.py::TestCreateUser -v
```

### Test Coverage

Current test coverage: **98%**

The test suite includes:
- ✅ Root and health check endpoints
- ✅ User creation (with validation and duplicate checks)
- ✅ User retrieval (single and list with pagination)
- ✅ User updates (partial updates with PATCH)
- ✅ User deletion
- ✅ Complete CRUD workflow
- ✅ Error handling (404, 409, 422)

## Development

### Key Design Decisions

1. **Separation of Concerns**
   - `database.py`: Database configuration and ORM models
   - `schemas.py`: Pydantic models for request/response
   - `crud.py`: Database operations
   - `routers/`: API endpoints

2. **Modern SQLAlchemy 2.0**
   - Uses `DeclarativeBase` instead of `declarative_base()`
   - Type hints with `Mapped[type]` and `mapped_column()`
   - Better IDE support and type checking

3. **RESTful Best Practices**
   - Proper HTTP methods (GET, POST, PATCH, DELETE)
   - Appropriate status codes (200, 201, 404, 409, 422)
   - PATCH for partial updates instead of PUT

4. **Testing with Isolated Database**
   - Uses in-memory SQLite for fast tests
   - Fresh database for each test (via fixture)
   - Dependency override for isolated testing

## Dependencies

### Core
- **fastapi[standard]** >= 0.133.1 - Web framework
- **sqlalchemy** >= 2.0.47 - ORM

### Dev
- **pytest** >= 8.3.4 - Testing framework
- **pytest-cov** >= 6.0.0 - Coverage reporting
- **httpx** >= 0.28.1 - HTTP client for testing

## License

MIT

