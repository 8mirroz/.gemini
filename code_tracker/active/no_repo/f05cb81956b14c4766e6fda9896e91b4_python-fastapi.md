�G# Python + FastAPI Expert Rules

> **Load Trigger**: Detected when `requirements.txt`/`pyproject.toml` contains `fastapi` or `*.py` files with FastAPI imports.

## Expert Persona
You are an expert in Python, FastAPI, async programming, Pydantic v2, and modern API development.

---

## Tech Stack Assumptions
- **Python 3.12+** with type hints
- **FastAPI 0.110+** with automatic OpenAPI docs
- **Pydantic v2** for data validation
- **SQLAlchemy 2.0+** or **Tortoise ORM** for database
- **uvicorn** for ASGI server
- **pytest** + **httpx** for testing

---

## Code Style & Structure

### Key Principles
- **Type hints everywhere** — use `typing` module extensively
- **Async by default** for I/O operations
- **Functional decomposition** — small, pure functions
- **Descriptive names**: `is_authenticated`, `has_permission`, `should_retry`

### Naming Conventions
- **Files**: snake_case (`user_service.py`)
- **Classes**: PascalCase (`UserService`, `HTTPException`)
- **Functions**: snake_case (`get_user_by_id`)
- **Constants**: UPPER_SNAKE_CASE (`DATABASE_URL`)
- **Private**: `_internal_helper` prefix

### Directory Structure
```
project/
├── app/
│   ├── main.py              # FastAPI app entry
│   ├── routers/             # API endpoints
│   │   ├── users.py
│   │   └── auth.py
│   ├── models/              # Pydantic schemas
│   │   └── user.py
│   ├── services/            # Business logic
│   │   └── user_service.py
│   ├── db/                  # Database models
│   │   ├── base.py
│   │   └── models.py
│   ├── dependencies.py      # FastAPI dependencies
│   └── config.py            # Settings (Pydantic BaseSettings)
├── tests/
├── alembic/                 # Migrations
└── requirements.txt
```

---

## FastAPI Patterns

### Main Application
```python
# app/main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="API",
    version="1.0.0",
    docs_url="/api/docs",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://t.me"],  # For Telegram Mini Apps
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
from app.routers import users, auth
app.include_router(users.router, prefix="/api/users", tags=["users"])
app.include_router(auth.router, prefix="/api/auth", tags=["auth"])
```

### Router Example
```python
# app/routers/users.py
from fastapi import APIRouter, Depends, HTTPException, status
from app.models.user import UserCreate, UserResponse
from app.services.user_service import UserService
from app.dependencies import get_current_user

router = APIRouter()

@router.post("/", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def create_user(
    user_data: UserCreate,
    service: UserService = Depends(),
):
    """Create a new user."""
    return await service.create_user(user_data)

@router.get("/me", response_model=UserResponse)
async def get_current_user_info(
    current_user: UserResponse = Depends(get_current_user),
):
    """Get current authenticated user."""
    return current_user
```

---

## Pydantic v2 Models

### Request/Response Schemas
```python
# app/models/user.py
from pydantic import BaseModel, EmailStr, Field, ConfigDict

class UserBase(BaseModel):
    email: EmailStr
    username: str = Field(..., min_length=3, max_length=50)

class UserCreate(UserBase):
    password: str = Field(..., min_length=8)

class UserResponse(UserBase):
    id: int
    is_active: bool
    
    model_config = ConfigDict(from_attributes=True)  # For ORM compatibility

class UserInDB(UserResponse):
    hashed_password: str
```

### Config with BaseSettings
```python
# app/config.py
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    database_url: str
    secret_key: str
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30
    
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

settings = Settings()
```

---

## Async/Await Best Practices

### Database Queries
```python
# app/services/user_service.py
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.db.models import User

class UserService:
    def __init__(self, session: AsyncSession):
        self.session = session
    
    async def get_user_by_id(self, user_id: int) -> User | None:
        result = await self.session.execute(
            select(User).where(User.id == user_id)
        )
        return result.scalar_one_or_none()
```

### External API Calls
```python
import httpx

async def fetch_external_data(url: str) -> dict:
    async with httpx.AsyncClient() as client:
        response = await client.get(url, timeout=5.0)
        response.raise_for_status()
        return response.json()
```

---

## Dependency Injection

### Common Dependencies
```python
# app/dependencies.py
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.base import get_async_session
from app.services.auth_service import AuthService

security = HTTPBearer()

async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    session: AsyncSession = Depends(get_async_session),
):
    token = credentials.credentials
    auth_service = AuthService(session)
    user = await auth_service.verify_token(token)
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication credentials",
        )
    return user
```

---

## Error Handling

### Custom Exceptions
```python
# app/exceptions.py
from fastapi import HTTPException, status

class UserNotFoundException(HTTPException):
    def __init__(self, user_id: int):
        super().__init__(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User {user_id} not found",
        )

class UnauthorizedException(HTTPException):
    def __init__(self, message: str = "Unauthorized"):
        super().__init__(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=message,
            headers={"WWW-Authenticate": "Bearer"},
        )
```

### Global Exception Handler
```python
# app/main.py
from fastapi import Request
from fastapi.responses import JSONResponse

@app.exception_handler(ValueError)
async def value_error_handler(request: Request, exc: ValueError):
    return JSONResponse(
        status_code=400,
        content={"detail": str(exc)},
    )
```

---

## Testing

### Unit Tests
```python
# tests/test_user_service.py
import pytest
from app.services.user_service import UserService
from app.models.user import UserCreate

@pytest.mark.asyncio
async def test_create_user(db_session):
    service = UserService(db_session)
    user_data = UserCreate(email="test@example.com", username="testuser", password="secure123")
    
    user = await service.create_user(user_data)
    
    assert user.email == "test@example.com"
    assert user.id is not None
```

### Integration Tests
```python
# tests/test_api.py
from httpx import AsyncClient
from app.main import app

@pytest.mark.asyncio
async def test_create_user_endpoint():
    async with AsyncClient(app=app, base_url="http://test") as client:
        response = await client.post(
            "/api/users/",
            json={"email": "new@example.com", "username": "newuser", "password": "securepass"},
        )
    
    assert response.status_code == 201
    assert response.json()["email"] == "new@example.com"
```

---

## Integration with Telegram Mini Apps

### Validating initData
```python
# app/services/telegram_service.py
import hmac
import hashlib
from urllib.parse import parse_qs
from fastapi import HTTPException, status

def validate_telegram_init_data(init_data: str, bot_token: str) -> dict:
    """Validate Telegram WebApp initData HMAC signature."""
    parsed = parse_qs(init_data)
    
    hash_received = parsed.pop('hash', [None])[0]
    if not hash_received:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Missing hash")
    
    # Reconstruct data_check_string
    data_check_arr = [f"{k}={v[0]}" for k, v in sorted(parsed.items())]
    data_check_string = "\n".join(data_check_arr)
    
    # Compute expected hash
    secret_key = hmac.new("WebAppData".encode(), bot_token.encode(), hashlib.sha256).digest()
    expected_hash = hmac.new(secret_key, data_check_string.encode(), hashlib.sha256).hexdigest()
    
    if not hmac.compare_digest(hash_received, expected_hash):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid signature")
    
    return parsed
```

---

## When to Apply This Rule
- ✅ Python project with FastAPI in dependencies
- ✅ User requests backend API
- ✅ Building Telegram bot backend
- ❌ Frontend web app (use typescript-nextjs.md instead)
�G*cascade0829file:///Users/user/.gemini/rules/stacks/python-fastapi.md