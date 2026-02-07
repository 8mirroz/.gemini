# Code Conventions - TG E-commerce Mini App

## Frontend (React + TypeScript)

### File Structure
```
src/
├── components/       # Reusable UI components
├── pages/           # Route-level components
├── hooks/           # Custom React hooks
├── services/        # API clients
├── utils/           # Helper functions
├── types/           # TypeScript definitions
└── styles/          # Global styles
```

### Naming Conventions

**Files:**
- Components: `PascalCase.tsx` (e.g., `ProductCard.tsx`)
- Hooks: `camelCase.ts` (e.g., `useCart.ts`)
- Utils: `camelCase.ts` (e.g., `formatPrice.ts`)
- Types: `PascalCase.types.ts` (e.g., `Product.types.ts`)

**Variables & Functions:**
- Variables: `camelCase` (e.g., `productList`, `isLoading`)
- Functions: `camelCase` (e.g., `fetchProducts`, `handleClick`)
- Constants: `UPPER_SNAKE_CASE` (e.g., `API_BASE_URL`, `MAX_CART_ITEMS`)
- React Components: `PascalCase` (e.g., `ProductCard`, `CartSheet`)

### TypeScript Standards

**Strict Mode Enabled:**
```json
{
  "compilerOptions": {
    "strict": true,
    "noImplicitAny": true,
    "strictNullChecks": true,
    "noUnusedLocals": true,
    "noUnusedParameters": true
  }
}
```

**Type Definitions:**
```typescript
// ✅ Good: Explicit types
interface Product {
  id: string;
  name: string;
  price: number;
  currency: 'RUB' | 'USD' | 'TON' | 'STARS';
}

// ❌ Bad: Implicit any
function processData(data) { ... }

// ✅ Good: Typed function
function processData(data: Product[]): void { ... }
```

### React Patterns

**Functional Components:**
```typescript
// ✅ Preferred: Arrow function with explicit return type
export const ProductCard: React.FC<ProductCardProps> = ({ product }) => {
  return <div>{product.name}</div>;
};

// ❌ Avoid: Class components
class ProductCard extends React.Component { ... }
```

**Hooks Usage:**
```typescript
// ✅ Custom hooks start with 'use'
export const useCart = () => {
  const [items, setItems] = useState<CartItem[]>([]);
  // ...
  return { items, addItem, removeItem };
};
```

**Props Destructuring:**
```typescript
// ✅ Destructure props in function signature
const Button: React.FC<ButtonProps> = ({ label, onClick, disabled = false }) => {
  return <button onClick={onClick} disabled={disabled}>{label}</button>;
};
```

### ESLint Configuration

**Base:** Airbnb config
```json
{
  "extends": ["airbnb", "airbnb-typescript"],
  "rules": {
    "react/react-in-jsx-scope": "off",
    "import/prefer-default-export": "off",
    "no-console": ["warn", { "allow": ["warn", "error"] }]
  }
}
```

### Testing

**Framework:** Jest + React Testing Library

**Test File Naming:** `ComponentName.test.tsx`

**Example:**
```typescript
describe('ProductCard', () => {
  it('should render product name', () => {
    render(<ProductCard product={mockProduct} />);
    expect(screen.getByText('Test Product')).toBeInTheDocument();
  });
});
```

**Coverage Target:** > 80%

---

## Backend (Python + FastAPI)

### File Structure
```
backend/
├── app/
│   ├── api/          # API routes
│   ├── models/       # SQLAlchemy models
│   ├── schemas/      # Pydantic schemas
│   ├── services/     # Business logic
│   └── utils/        # Helper functions
├── tests/
└── alembic/          # Database migrations
```

### Naming Conventions

**Files:**
- Modules: `snake_case.py` (e.g., `product_service.py`)
- Models: `snake_case.py` (e.g., `product.py`)
- Schemas: `snake_case.py` (e.g., `product_schema.py`)

**Variables & Functions:**
- Variables: `snake_case` (e.g., `product_list`, `is_active`)
- Functions: `snake_case` (e.g., `get_products`, `create_order`)
- Classes: `PascalCase` (e.g., `ProductService`, `OrderModel`)
- Constants: `UPPER_SNAKE_CASE` (e.g., `DATABASE_URL`, `MAX_PAGE_SIZE`)

### Type Hints (mypy strict)

```python
# ✅ Good: Full type annotations
def get_product(product_id: str) -> Product | None:
    return db.query(Product).filter(Product.id == product_id).first()

# ❌ Bad: No type hints
def get_product(product_id):
    return db.query(Product).filter(Product.id == product_id).first()
```

### Async/Await Pattern

**All I/O operations MUST be async:**
```python
# ✅ Good: Async database query
async def get_products(db: AsyncSession) -> list[Product]:
    result = await db.execute(select(Product))
    return result.scalars().all()

# ❌ Bad: Synchronous query
def get_products(db: Session) -> list[Product]:
    return db.query(Product).all()
```

### Pydantic Schemas

```python
from pydantic import BaseModel, Field, validator

class ProductCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=255)
    price: float = Field(..., gt=0)
    currency: Literal['RUB', 'USD', 'TON', 'STARS']
    
    @validator('price')
    def validate_price(cls, v):
        if v <= 0:
            raise ValueError('Price must be positive')
        return round(v, 2)
```

### Testing

**Framework:** pytest

**Test File Naming:** `test_module_name.py`

**Example:**
```python
@pytest.mark.asyncio
async def test_create_product(async_client: AsyncClient):
    response = await async_client.post(
        "/api/products",
        json={"name": "Test", "price": 100, "currency": "RUB"}
    )
    assert response.status_code == 201
    assert response.json()["name"] == "Test"
```

**Coverage Target:** > 80%

---

## Telegram Bot (aiogram 3.x)

### File Structure
```
bot/
├── handlers/         # Message/callback handlers
├── keyboards/        # Inline/reply keyboards
├── middlewares/      # Global interceptors
├── states/          # FSM states
└── utils/           # Helper functions
```

### Naming Conventions

**Handlers:**
- Functions: `snake_case` (e.g., `handle_start`, `process_payment`)
- Routers: `snake_case` (e.g., `product_router`, `cart_router`)

**FSM States:**
```python
class OrderForm(StatesGroup):
    waiting_for_address = State()
    waiting_for_phone = State()
    waiting_for_confirmation = State()
```

### Handler Pattern

```python
from aiogram import Router, F
from aiogram.types import Message

router = Router()

@router.message(F.text == "/start")
async def cmd_start(message: Message):
    await message.answer("Welcome to TG Shop!")
```

---

## Git Commit Messages

**Format:** `<type>(<scope>): <subject>`

**Types:**
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation
- `style`: Formatting
- `refactor`: Code restructuring
- `test`: Tests
- `chore`: Maintenance

**Examples:**
```
feat(cart): add quantity selector
fix(api): handle null product images
docs(readme): update deployment instructions
```

---

## Code Review Checklist

- [ ] TypeScript strict mode passes
- [ ] No `any` types (except justified cases)
- [ ] All async operations use `await`
- [ ] Tests written and passing (>80% coverage)
- [ ] ESLint/mypy passes with no warnings
- [ ] No console.log in production code
- [ ] Error handling implemented
- [ ] API responses validated with Pydantic
