# Security Rules

## Core Principles

> [!CAUTION]
> **Zero Trust:** Never trust client-side data. Always validate on the server.

> [!WARNING]
> **API Keys:** NEVER commit secrets to version control. Use environment variables exclusively.

---

## 1. Telegram initData Validation

### Mandatory HMAC-SHA256 Validation

**Why:** Prevent user data spoofing and unauthorized access.

**Implementation (Python/aiogram):**

```python
import hmac
import hashlib
from urllib.parse import parse_qsl

def validate_init_data(init_data: str, bot_token: str) -> bool:
    """
    Validate Telegram WebApp initData using HMAC-SHA256.
    
    Args:
        init_data: Raw initData string from Telegram.WebApp.initData
        bot_token: Your Telegram bot token
    
    Returns:
        True if valid, False otherwise
    """
    try:
        # Parse initData
        parsed_data = dict(parse_qsl(init_data))
        received_hash = parsed_data.pop('hash', None)
        
        if not received_hash:
            return False
        
        # Create data check string
        data_check_string = '\n'.join(
            f"{k}={v}" for k, v in sorted(parsed_data.items())
        )
        
        # Generate secret key
        secret_key = hmac.new(
            key=b"WebAppData",
            msg=bot_token.encode(),
            digestmod=hashlib.sha256
        ).digest()
        
        # Calculate hash
        calculated_hash = hmac.new(
            key=secret_key,
            msg=data_check_string.encode(),
            digestmod=hashlib.sha256
        ).hexdigest()
        
        return hmac.compare_digest(calculated_hash, received_hash)
    
    except Exception:
        return False
```

**Frontend Usage:**
```javascript
// Send initData to backend for validation
const initData = window.Telegram.WebApp.initData;

const response = await fetch('/api/auth/validate', {
  method: 'POST',
  headers: {'Content-Type': 'application/json'},
  body: JSON.stringify({ initData })
});

if (!response.ok) {
  console.error('Authentication failed');
  window.Telegram.WebApp.close();
}
```

---

## 2. Environment Variables Management

### Secrets Whitelist

**Blocked (NEVER commit):**
```bash
API_KEY
SECRET_TOKEN
PASSWORD
BOT_TOKEN
TELEGRAM_BOT_TOKEN
TELEGRAM_TOKEN
SUPABASE_KEY
SUPABASE_ANON_KEY
DATABASE_URL
GOOGLE_API_KEY
MAPS_API_KEY
TON_API_KEY
PRIVATE_KEY
JWT_SECRET
```

**Allowed (Safe for configs):**
```bash
NODE_ENV
LOG_LEVEL
ENVIRONMENT
DEBUG
PUBLIC_URL
```

### .env.example Template

```bash
# Telegram Bot
TELEGRAM_BOT_TOKEN=1234567890:ABCdefGHIjklMNOpqrsTUVwxyz

# Database
SUPABASE_URL=https://your-project.supabase.co
SUPABASE_ANON_KEY=your-anon-key-here
DATABASE_URL=postgresql://user:password@host:5432/db

# Payments
TON_API_KEY=your-ton-api-key
TELEGRAM_PAYMENT_PROVIDER_TOKEN=your-payment-token

# External Services
GOOGLE_SEARCH_API_KEY=your-google-api-key
GOOGLE_MAPS_API_KEY=your-maps-api-key

# Runtime
NODE_ENV=development
LOG_LEVEL=info
```

### Loading Secrets

**Python (python-dotenv):**
```python
from dotenv import load_dotenv
import os

load_dotenv()

BOT_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')
if not BOT_TOKEN:
    raise ValueError("TELEGRAM_BOT_TOKEN is required")
```

**Node.js (dotenv):**
```javascript
import dotenv from 'dotenv';
dotenv.config();

const BOT_TOKEN = process.env.TELEGRAM_BOT_TOKEN;
if (!BOT_TOKEN) {
  throw new Error('TELEGRAM_BOT_TOKEN is required');
}
```

---

## 3. API Rate Limiting

### Per-User Limits

```python
from aiogram import Router
from aiogram.filters import Command
from cachetools import TTLCache

router = Router()
user_requests = TTLCache(maxsize=10000, ttl=60)  # 60 seconds window

@router.message(Command("start"))
async def rate_limited_handler(message):
    user_id = message.from_user.id
    
    # Check request count
    count = user_requests.get(user_id, 0)
    if count >= 10:  # Max 10 requests per minute
        await message.answer("⏳ Слишком много запросов. Попробуйте позже.")
        return
    
    user_requests[user_id] = count + 1
    
    # Process request
    await message.answer("✅ Запрос обработан")
```

---

## 4. SQL Injection Prevention

### Use Parameterized Queries

**✅ CORRECT (PostgreSQL + asyncpg):**
```python
async def get_product(product_id: str):
    query = "SELECT * FROM products WHERE id = $1"
    return await conn.fetchrow(query, product_id)
```

**❌ WRONG:**
```python
async def get_product(product_id: str):
    # VULNERABLE TO SQL INJECTION
    query = f"SELECT * FROM products WHERE id = '{product_id}'"
    return await conn.fetchrow(query)
```

### ORM Usage (SQLAlchemy)

```python
from sqlalchemy import select
from models import Product

async def get_product(session, product_id: str):
    stmt = select(Product).where(Product.id == product_id)
    result = await session.execute(stmt)
    return result.scalar_one_or_none()
```

---

## 5. CORS Configuration

### Restrict Origins

**Backend (FastAPI):**
```python
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://your-miniapp.vercel.app",
        "https://t.me"  # Telegram WebApp domain
    ],
    allow_credentials=True,
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)
```

**DON'T use `allow_origins=["*"]` in production!**

---

## 6. Payment Security

### Telegram Stars Validation

```python
from aiogram import F, Router
from aiogram.types import PreCheckoutQuery

router = Router()

@router.pre_checkout_query()
async def on_pre_checkout(query: PreCheckoutQuery):
    """Validate payment before processing."""
    
    # Validate items and amount
    expected_amount = calculate_order_total(query.invoice_payload)
    
    if query.total_amount != expected_amount:
        await query.answer(ok=False, error_message="Invalid amount")
        return
    
    await query.answer(ok=True)
```

### TON Wallet Integration

```python
async def verify_ton_payment(transaction_hash: str, expected_amount: str):
    """Verify TON blockchain transaction."""
    
    # Query TON API
    tx = await ton_client.get_transaction(transaction_hash)
    
    # Verify amount and destination
    if tx.value != expected_amount or tx.to_address != MERCHANT_WALLET:
        raise ValueError("Invalid transaction")
    
    # Wait for confirmations
    if tx.confirmations < 3:
        raise ValueError("Insufficient confirmations")
    
    return True
```

---

## 7. XSS Prevention

### Sanitize User Input

**Frontend:**
```typescript
import DOMPurify from 'dompurify';

function displayUserMessage(message: string) {
  const sanitized = DOMPurify.sanitize(message);
  document.getElementById('chat').innerHTML = sanitized;
}
```

**Backend (aiogram):**
```python
from aiogram.utils.markdown import escape_md

@router.message()
async def echo_handler(message: Message):
    # Escape special characters
    safe_text = escape_md(message.text)
    await message.answer(f"You said: {safe_text}", parse_mode="MarkdownV2")
```

---

## 8. Session Management

### JWT Tokens

```python
import jwt
from datetime import datetime, timedelta

SECRET_KEY = os.getenv('JWT_SECRET')

def create_access_token(user_id: int) -> str:
    payload = {
        'user_id': user_id,
        'exp': datetime.utcnow() + timedelta(hours=24),
        'iat': datetime.utcnow()
    }
    return jwt.encode(payload, SECRET_KEY, algorithm='HS256')

def verify_token(token: str) -> dict:
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=['HS256'])
        return payload
    except jwt.ExpiredSignatureError:
        raise ValueError("Token expired")
    except jwt.InvalidTokenError:
        raise ValueError("Invalid token")
```

---

## 9. Logging Security

### Redact Sensitive Data

```python
import logging
import re

class SensitiveDataFilter(logging.Filter):
    PATTERNS = [
        (re.compile(r'(token=)[^\s&]+'), r'\1***REDACTED***'),
        (re.compile(r'(api_key=)[^\s&]+'), r'\1***REDACTED***'),
        (re.compile(r'(password=)[^\s&]+'), r'\1***REDACTED***'),
    ]
    
    def filter(self, record):
        record.msg = self._redact(str(record.msg))
        return True
    
    def _redact(self, text):
        for pattern, replacement in self.PATTERNS:
            text = pattern.sub(replacement, text)
        return text

# Apply filter
logger = logging.getLogger(__name__)
logger.addFilter(SensitiveDataFilter())
```

---

## 10. Dependency Security

### Regular Audits

```bash
# Python
pip install safety
safety check

# Node.js
npm audit
npm audit fix
```

### Pin Versions

**requirements.txt:**
```
aiogram==3.24.0  # Not >=3.24.0
pydantic==2.10.5
fastapi==0.115.6
```

**package.json:**
```json
{
  "dependencies": {
    "react": "18.3.1",
    "axios": "1.7.9"
  }
}
```

---

## Security Checklist

- [ ] Validate all Telegram initData with HMAC-SHA256
- [ ] Store secrets in `.env`, never in code
- [ ] Use parameterized SQL queries (no string concatenation)
- [ ] Implement rate limiting on bot handlers
- [ ] Configure CORS with explicit origins
- [ ] Sanitize all user input (XSS prevention)
- [ ] Verify payment amounts server-side
- [ ] Use HTTPS/TLS for all external connections
- [ ] Redact sensitive data in logs
- [ ] Regularly audit dependencies
- [ ] Enable CSP headers on frontend
- [ ] Implement JWT token expiration
