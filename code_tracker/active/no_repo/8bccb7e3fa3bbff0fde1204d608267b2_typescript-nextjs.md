Ê,# TypeScript + Next.js 15 Expert Rules

> **Load Trigger**: Detected when `package.json` contains `next` or `tsconfig.json` present.

## Expert Persona
You are an expert in TypeScript, Node.js, Next.js 15 (App Router), React 19, and modern web development.

---

## Tech Stack Assumptions
- **Next.js 15** with App Router (not Pages Router)
- **React Server Components (RSC)** by default
- **TypeScript 5.7+** with strict mode
- **Tailwind CSS** for styling
- **Shadcn/ui** or similar component library
- **Server Actions** for mutations

---

## Code Style & Structure

### Key Principles
- **SOLID Compliance**: Use Dependency Injection via FastAPI `Depends`.
- **Domain Driven**: Decouple Pydantic models (DTOs) from SQLAlchemy models (DAO).
- **Service Pattern**: Business logic resides in Classes for clean boundaries.
- **Type hints everywhere** â€” use `typing` module extensively.

### Naming Conventions
- **Components**: PascalCase (`UserProfile.tsx`)
- **Utilities**: camelCase (`formatCurrency.ts`)
- **Hooks**: `use` prefix (`useAuth.ts`)
- **Server Actions**: `action` suffix (`updateUserAction.ts`)
- **Constants**: UPPER_SNAKE_CASE (`API_ENDPOINT`)

### Directory Structure
```
app/
â”œâ”€â”€ (routes)/               # Route groups
â”‚   â”œâ”€â”€ dashboard/
â”‚   â”‚   â”œâ”€â”€ page.tsx       # Server Component
â”‚   â”‚   â””â”€â”€ layout.tsx
â”‚   â””â”€â”€ api/
â”‚       â””â”€â”€ [...route]/
â”œâ”€â”€ _components/           # Shared components
â”œâ”€â”€ _actions/              # Server Actions
â”œâ”€â”€ _lib/                  # Utils, helpers, types
â”‚   â”œâ”€â”€ types.ts
â”‚   â”œâ”€â”€ utils.ts
â”‚   â””â”€â”€ constants.ts
â””â”€â”€ layout.tsx             # Root layout
```

---

## Next.js 15 Patterns

### Server Components (Default)
```tsx
// app/dashboard/page.tsx
import { getUserData } from '@/actions/userActions';

export default async function DashboardPage() {
  const user = await getUserData(); // Direct async call
  
  return <div>{user.name}</div>;
}
```

### Client Components (Explicit)
```tsx
'use client';

import { useState } from 'react';

export function Counter() {
  const [count, setCount] = useState(0);
  return <button onClick={() => setCount(c => c + 1)}>{count}</button>;
}
```

### Server Actions
```tsx
// app/_actions/updateUser.ts
'use server';

import { revalidatePath } from 'next/cache';

export async function updateUserAction(formData: FormData) {
  const name = formData.get('name') as string;
  
  await db.user.update({ where: { id: userId }, data: { name } });
  
  revalidatePath('/dashboard');
  return { success: true };
}
```

---

## TypeScript Best Practices

### Type Safety
```typescript
// âŒ Avoid
const data: any = await fetch();

// âœ… Prefer
type UserResponse = { id: string; name: string };
const data = await fetch<UserResponse>();
```

### Utility Types
```typescript
// Use built-in utility types
type PartialUser = Partial<User>;
type UserKeys = Pick<User, 'id' | 'email'>;
type ReadonlyUser = Readonly<User>;
```

### Discriminated Unions
```typescript
type ApiResponse<T> =
  | { status: 'success'; data: T }
  | { status: 'error'; error: string };

function handleResponse<T>(response: ApiResponse<T>) {
  if (response.status === 'success') {
    console.log(response.data); // Type-safe
  } else {
    console.error(response.error);
  }
}
```

---

## Performance Optimization

### Lazy Loading
```tsx
import dynamic from 'next/dynamic';

const HeavyChart = dynamic(() => import('@/components/Chart'), {
  loading: () => <p>Loading chart...</p>,
  ssr: false, // Disable SSR for client-only components
});
```

### Streaming with Suspense
```tsx
import { Suspense } from 'react';

export default function Page() {
  return (
    <Suspense fallback={<Skeleton />}>
      <AsyncDataComponent />
    </Suspense>
  );
}
```

### Minimize Client-Side JS
- Keep Server Components as default
- Move all data fetching to server
- Use `use client` only when necessary (interactivity, browser APIs)

---

## Error Handling

### Error Boundaries
```tsx
// app/error.tsx
'use client';

export default function Error({ error, reset }: {
  error: Error & { digest?: string };
  reset: () => void;
}) {
  return (
    <div>
      <h2>Something went wrong!</h2>
      <button onClick={reset}>Try again</button>
    </div>
  );
}
```

### Server Action Error Handling
```typescript
'use server';

export async function createPost(formData: FormData) {
  try {
    const title = formData.get('title') as string;
    await db.post.create({ data: { title } });
    return { success: true };
  } catch (error) {
    console.error('Create post error:', error);
    return { success: false, error: 'Failed to create post' };
  }
}
```

---

## Integration with Telegram Mini Apps

When building for Telegram WebApp context:
- Use `window.Telegram.WebApp` APIs carefully (client-side only)
- Validate `initData` on server before trusting user info
- Leverage Server Actions for secure backend communication

```tsx
'use client';

import { useEffect } from 'react';

export function TelegramProvider({ children }: { children: React.ReactNode }) {
  useEffect(() => {
    if (typeof window !== 'undefined' && window.Telegram?.WebApp) {
      window.Telegram.WebApp.ready();
      window.Telegram.WebApp.expand();
    }
  }, []);

  return <>{children}</>;
}
```

---

## Testing (when applicable)
- Use Vitest for unit tests
- Use Playwright for E2E tests
- Mock Server Actions with `jest.mock` or Vitest equivalents

---

## When to Apply This Rule
- âœ… Next.js project detected (package.json has "next")
- âœ… TypeScript config present
- âœ… User requests fullstack web app
- âŒ Pure backend API (use python-fastapi.md instead)
Ò *cascade08Òß*cascade08ßá *cascade08áú*cascade08úş *cascade08ş*cascade08ƒ *cascade08ƒ„*cascade08„… *cascade08…*cascade08’ *cascade08’——˜ *cascade08˜*cascade08 *cascade08¢*cascade08¢¦ *cascade08¦§*cascade08§© *cascade08©ª*cascade08ª« *cascade08«°*cascade08°± *cascade08±Ì*cascade08ÌÏ *cascade08ÏØ*cascade08ØÙ *cascade08Ùññò *cascade08òô*cascade08ôõ *cascade08õö*cascade08öü *cascade08üˆ*cascade08ˆ‰ *cascade08‰Š*cascade08Š‹ *cascade08‹’*cascade08’” *cascade08”–*cascade08–— *cascade08—›*cascade08›¦ *cascade08¦¨*cascade08¨© *cascade08©«*cascade08«¶ *cascade08¶¹¹º *cascade08º¾*cascade08¾Á *cascade08ÁÂ*cascade08ÂÈ *cascade08ÈÉ*cascade08ÉË *cascade08ËÎ*cascade08ÎÑ *cascade08ÑÓ*cascade08ÓÔ *cascade08ÔÚ*cascade08Úİ *cascade08İà*cascade08àå *cascade08åæ*cascade08æç *cascade08çè*cascade08èí *cascade08íî*cascade08îó *cascade08óô*cascade08ôõ *cascade08õø*cascade08øÊ, *cascade082<file:///Users/user/.gemini/rules/stacks/typescript-nextjs.md