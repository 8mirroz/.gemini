# Data Validation Schemas

## Overview
This document defines JSON schemas for structured outputs in the Telegram Mini App development workflow. All API responses, form submissions, and data transfers should conform to these schemas.

## Why Use Schemas?

1. **Type Safety:** Catch errors at compile/validation time
2. **API Consistency:** Ensure predictable data structures
3. **Documentation:** Self-documenting API contracts
4. **Client Generation:** Auto-generate TypeScript interfaces

---

## Core Schemas

### 1. Product Catalog Response

Used for: Product listing API, category pages, search results

```json
{
  "type": "object",
  "properties": {
    "products": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "id": {"type": "string"},
          "name": {"type": "string", "minLength": 1, "maxLength": 200},
          "description": {"type": "string", "maxLength": 1000},
          "price": {"type": "number", "minimum": 0},
          "currency": {"type": "string", "enum": ["RUB", "USD", "TON", "STARS"]},
          "image_url": {"type": "string", "format": "uri"},
          "category": {"type": "string"},
          "in_stock": {"type": "boolean"},
          "metadata": {
            "type": "object",
            "description": "Custom product attributes"
          }
        },
        "required": ["id", "name", "price", "currency", "in_stock"]
      }
    },
    "total_count": {"type": "integer", "minimum": 0},
    "page": {"type": "integer", "minimum": 1},
    "page_size": {"type": "integer", "minimum": 1, "maximum": 100},
    "has_more": {"type": "boolean"}
  },
  "required": ["products", "total_count", "has_more"]
}
```

**Usage with Gemini API:**
```javascript
const response = await gemini.generateContent({
  model: "gemini-2.0-flash-exp",
  contents: prompt,
  generationConfig: {
    responseMimeType: "application/json",
    responseSchema: productCatalogSchema
  }
});
```

---

### 2. Cart Item Validation

Used for: Add to cart, update quantity, cart display

```json
{
  "type": "object",
  "properties": {
    "product_id": {"type": "string"},
    "quantity": {"type": "integer", "minimum": 1, "maximum": 999},
    "price_per_unit": {"type": "number", "minimum": 0},
    "subtotal": {"type": "number", "minimum": 0},
    "selected_options": {
      "type": "object",
      "description": "Product customization (size, color, etc.)"
    },
    "added_at": {"type": "integer", "description": "Unix timestamp"}
  },
  "required": ["product_id", "quantity", "price_per_unit", "subtotal"]
}
```

---

### 3. Order Checkout Schema

Used for: Checkout flow, order creation, payment processing

```json
{
  "type": "object",
  "properties": {
    "order_id": {"type": "string"},
    "user_id": {"type": "integer"},
    "items": {
      "type": "array",
      "items": {"$ref": "#/definitions/cart_item"},
      "minItems": 1
    },
    "total_amount": {"type": "number", "minimum": 0},
    "currency": {"type": "string", "enum": ["RUB", "USD", "TON", "STARS"]},
    "payment_method": {
      "type": "string",
      "enum": ["telegram_stars", "ton_wallet", "bank_card", "invoice"]
    },
    "delivery_info": {
      "type": "object",
      "properties": {
        "type": {"type": "string", "enum": ["pickup", "courier", "postal"]},
        "address": {"type": "string"},
        "phone": {"type": "string", "pattern": "^\\+?[1-9]\\d{1,14}$"},
        "notes": {"type": "string", "maxLength": 500}
      },
      "required": ["type"]
    },
    "status": {
      "type": "string",
      "enum": ["pending", "processing", "paid", "shipped", "delivered", "cancelled"]
    },
    "created_at": {"type": "integer"},
    "updated_at": {"type": "integer"}
  },
  "required": ["order_id", "user_id", "items", "total_amount", "currency", "payment_method", "status"]
}
```

---

### 4. Telegram initData Validation

Used for: User authentication, session validation

```json
{
  "type": "object",
  "properties": {
    "user": {
      "type": "object",
      "properties": {
        "id": {"type": "integer"},
        "first_name": {"type": "string"},
        "last_name": {"type": "string"},
        "username": {"type": "string"},
        "language_code": {"type": "string", "pattern": "^[a-z]{2}$"}
      },
      "required": ["id"]
    },
    "auth_date": {"type": "integer"},
    "hash": {"type": "string", "minLength": 64, "maxLength": 64},
    "query_id": {"type": "string"},
    "is_valid": {"type": "boolean"}
  },
  "required": ["user", "auth_date", "hash", "is_valid"]
}
```

---

## Validation Best Practices

### 1. Always Use `required`
Specify mandatory fields to catch missing data early:
```json
"required": ["id", "name", "price"]
```

### 2. Constrain Enums
Use `enum` for predictable values:
```json
"currency": {"enum": ["RUB", "USD", "TON", "STARS"]}
```

### 3. Set Length Limits
Prevent excessive input:
```json
"description": {"maxLength": 1000},
"quantity": {"minimum": 1, "maximum": 999}
```

### 4. Pattern Validation
Use regex for specific formats:
```json
"phone": {"pattern": "^\\+?[1-9]\\d{1,14}$"}
```

### 5. Disable Additional Properties
Strict schema adherence:
```json
"additionalProperties": false
```

---

## Integration Examples

### Frontend (TypeScript)

```typescript
// Auto-generate from schema
import { ProductCatalogResponse } from './generated/schemas';

async function fetchProducts(): Promise<ProductCatalogResponse> {
  const response = await fetch('/api/products');
  const data = await response.json();
  
  // Runtime validation with Zod (generated from JSON Schema)
  return ProductCatalogResponseSchema.parse(data);
}
```

### Backend (Python + Pydantic)

```python
from pydantic import BaseModel, Field
from typing import List, Literal

class CartItem(BaseModel):
    product_id: str
    quantity: int = Field(ge=1, le=999)
    price_per_unit: float = Field(ge=0)
    subtotal: float = Field(ge=0)

class OrderCheckout(BaseModel):
    order_id: str
    user_id: int
    items: List[CartItem] = Field(min_items=1)
    total_amount: float = Field(ge=0)
    currency: Literal["RUB", "USD", "TON", "STARS"]
    payment_method: Literal["telegram_stars", "ton_wallet", "bank_card", "invoice"]
    status: Literal["pending", "processing", "paid", "shipped", "delivered", "cancelled"]
```

---

## Schema Registry

All schemas are stored in:
- **Source:** `mcp-tool-schemas.json`
- **Generated TS:** `frontend/src/types/api.ts` (via `json-schema-to-typescript`)
- **Generated Python:** `backend/app/schemas/` (via `datamodel-code-generator`)

### Regenerate Types

```bash
# Frontend
npm run generate:types

# Backend
poetry run datamodel-codegen --input mcp-tool-schemas.json --output app/schemas/
```

---

## References

- [JSON Schema Specification](https://json-schema.org/)
- [Gemini Structured Outputs](https://ai.google.dev/gemini-api/docs/structured-output)
- [Pydantic Documentation](https://docs.pydantic.dev/)
- [Zod TypeScript Validation](https://zod.dev/)
