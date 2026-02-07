---
description: Error handling, retry strategies, and recovery patterns for robust agent operations
---

# Error Handling & Recovery

## Overview
Comprehensive error handling framework with retry strategies, circuit breakers, and checkpointing for long-running processes.

---

## 1. Retry Strategy

### Exponential Backoff

```javascript
async function retryWithBackoff(fn, maxRetries = 3) {
  const delays = [1000, 2000, 4000, 8000]; // 1s, 2s, 4s, 8s
  
  for (let attempt = 0; attempt <= maxRetries; attempt++) {
    try {
      return await fn();
    } catch (error) {
      if (attempt === maxRetries) throw error;
      
      const delay = delays[attempt];
      console.warn(`Attempt ${attempt + 1} failed, retrying in ${delay}ms...`);
      await new Promise(resolve => setTimeout(resolve, delay));
    }
  }
}

// Usage
const data = await retryWithBackoff(() => fetch('/api/products'));
```

### Python Implementation

```python
import asyncio
from functools import wraps

def retry_with_backoff(max_retries=3):
    def decorator(func):
        @wraps(func)
        async def wrapper(*args, **kwargs):
            delays = [1, 2, 4, 8]  # seconds
            
            for attempt in range(max_retries + 1):
                try:
                    return await func(*args, **kwargs)
                except Exception as e:
                    if attempt == max_retries:
                        raise
                    
                    delay = delays[attempt]
                    print(f"Attempt {attempt + 1} failed: {e}. Retrying in {delay}s...")
                    await asyncio.sleep(delay)
        
        return wrapper
    return decorator

# Usage
@retry_with_backoff(max_retries=3)
async def fetch_data():
    async with aiohttp.ClientSession() as session:
        async with session.get('/api/products') as resp:
            return await resp.json()
```

---

## 2. Circuit Breaker Pattern

### Prevent Cascading Failures

```typescript
class CircuitBreaker {
  private failureCount = 0;
  private lastFailureTime?: number;
  private state: 'CLOSED' | 'OPEN' | 'HALF_OPEN' = 'CLOSED';
  
  constructor(
    private threshold = 5,
    private timeout = 60000 // 60s
  ) {}
  
  async execute<T>(fn: () => Promise<T>): Promise<T> {
    if (this.state === 'OPEN') {
      if (Date.now() - this.lastFailureTime! > this.timeout) {
        this.state = 'HALF_OPEN';
      } else {
        throw new Error('Circuit breaker is OPEN');
      }
    }
    
    try {
      const result = await fn();
      this.onSuccess();
      return result;
    } catch (error) {
      this.onFailure();
      throw error;
    }
  }
  
  private onSuccess() {
    this.failureCount = 0;
    this.state = 'CLOSED';
  }
  
  private onFailure() {
    this.failureCount++;
    this.lastFailureTime = Date.now();
    
    if (this.failureCount >= this.threshold) {
      this.state = 'OPEN';
      console.error('Circuit breaker opened due to excessive failures');
    }
  }
}

// Usage
const breaker = new CircuitBreaker(5, 60000);
const data = await breaker.execute(() => fetchFromMCP());
```

---

## 3. Checkpoint Pattern

### Save State for Long-Running Processes

```javascript
// .agent/workflows/checkpoints/state.json
const CHECKPOINT_DIR = '.agent/workflows/checkpoints';

async function saveCheckpoint(state) {
  const checkpoint = {
    timestamp: Date.now(),
    workflow: state.workflowName,
    step: state.currentStep,
    data: state.data,
    nextAction: state.nextAction
  };
  
  await fs.writeFile(
    `${CHECKPOINT_DIR}/${state.workflowName}.json`,
    JSON.stringify(checkpoint, null, 2)
  );
}

async function loadCheckpoint(workflowName) {
  try {
    const data = await fs.readFile(`${CHECKPOINT_DIR}/${workflowName}.json`, 'utf-8');
    return JSON.parse(data);
  } catch {
    return null;
  }
}

// Usage in long workflow
async function processLargeBatch(items) {
  const checkpoint = await loadCheckpoint('batch-processing');
  const startIndex = checkpoint?.step || 0;
  
  for (let i = startIndex; i < items.length; i++) {
    await processItem(items[i]);
    
    // Save checkpoint every 10 items
    if (i % 10 === 0) {
      await saveCheckpoint({
        workflowName: 'batch-processing',
        currentStep: i,
        data: { processed: i, total: items.length },
        nextAction: 'process_batch'
      });
    }
  }
}
```

---

## 4. Error Categories & Responses

### Rate Limit Errors

```python
from aiogram import Router
from aiogram.exceptions import TelegramRetryAfter

router = Router()

@router.message()
async def handle_with_rate_limit(message):
    try:
        await message.answer("Processing...")
    except TelegramRetryAfter as e:
        # Wait and retry
        await asyncio.sleep(e.retry_after)
        await message.answer("Processing...")
```

### Invalid JSON Responses

```typescript
async function parseWithValidation<T>(
  response: Response,
  schema: ZodSchema<T>
): Promise<T> {
  try {
    const json = await response.json();
    return schema.parse(json); // Zod validation
  } catch (error) {
    if (error instanceof SyntaxError) {
      console.error('Invalid JSON response');
    } else {
      console.error('Schema validation failed:', error);
    }
    throw new Error('Invalid API response');
  }
}
```

### Context Overflow

```javascript
// When prompt exceeds token limit
async function handleContextOverflow(prompt) {
  const tokenCount = await countTokens(prompt);
  
  if (tokenCount > 32000) { // Gemini Pro limit
    // Strategy 1: Summarize
    const summary = await summarizeText(prompt);
    return generateWithPrompt(summary);
  }
  
  // Strategy 2: Chunk processing
  const chunks = splitIntoChunks(prompt, 8000);
  const results = [];
  
  for (const chunk of chunks) {
    const result = await generateWithPrompt(chunk);
    results.push(result);
  }
  
  return mergeResults(results);
}
```

### API Timeout

```typescript
async function fetchWithTimeout(url: string, timeout = 10000) {
  const controller = new AbortController();
  const timeoutId = setTimeout(() => controller.abort(), timeout);
  
  try {
    const response = await fetch(url, { signal: controller.signal });
    clearTimeout(timeoutId);
    return response;
  } catch (error) {
    if (error.name === 'AbortError') {
      // Fallback to alternative model
      return fetchFromFallbackModel(url);
    }
    throw error;
  }
}
```

---

## 5. Model Fallback Chain

### Gemini Flash → Pro → Claude

```typescript
const MODEL_CHAIN = [
  { name: 'gemini-2.0-flash-exp', timeout: 5000 },
  { name: 'gemini-2.5-pro', timeout: 10000 },
  { name: 'claude-4.5-sonnet', timeout: 15000 }
];

async function generateWithFallback(prompt: string) {
  for (const model of MODEL_CHAIN) {
    try {
      console.log(`Trying ${model.name}...`);
      return await generateContent(prompt, model.name, model.timeout);
    } catch (error) {
      console.warn(`${model.name} failed:`, error.message);
    }
  }
  
  throw new Error('All models failed');
}
```

---

## 6. Global Error Handler

### Aiogram Middleware

```python
from aiogram import BaseMiddleware
from typing import Callable, Dict, Any, Awaitable

class ErrorHandlingMiddleware(BaseMiddleware):
    async def __call__(
        self,
        handler: Callable[[Message, Dict[str, Any]], Awaitable[Any]],
        event: Message,
        data: Dict[str, Any]
    ) -> Any:
        try:
            return await handler(event, data)
        except TelegramRetryAfter as e:
            await asyncio.sleep(e.retry_after)
            return await handler(event, data)
        except Exception as e:
            logging.error(f"Unhandled error: {e}", exc_info=True)
            await event.answer("❌ Произошла ошибка. Попробуйте позже.")
```

---

## 7. Monitoring & Alerts

### Log Errors to Telemetry

```javascript
import fs from 'fs/promises';

async function logError(error, context) {
  const telemetry = {
    timestamp: Date.now(),
    error: {
      message: error.message,
      stack: error.stack,
      type: error.constructor.name
    },
    context: context,
    retryAttempt: context.attempt || 0
  };
  
  // Append to telemetry file
  const logPath = 'telemetry/errors.jsonl';
  await fs.appendFile(logPath, JSON.stringify(telemetry) + '\n');
  
  // Alert if critical
  if (context.severity === 'critical') {
    await sendTelegramAlert(error.message);
  }
}
```

---

## Error Response Matrix

| Error Type | Action | Fallback | Notify User |
|------------|--------|----------|-------------|
| Rate Limit | Wait + Retry | None | No (transparent) |
| Invalid JSON | Schema validation | Retry with different format | No |
| Context Overflow | Summarize/chunk | Shorter prompt | Yes (if chunking fails) |
| API Timeout | Fallback model | Manual retry button | Yes |
| Auth Failure | Re-validate initData | Force logout | Yes |
| Payment Error | Retry payment | Contact support | Yes |
| Network Error | Exponential backoff (3x) | Offline mode | Yes (after retries) |

---

## Testing Error Scenarios

```typescript
describe('Error Handling', () => {
  it('should retry on rate limit', async () => {
    const mockFetch = vi.fn()
      .mockRejectedValueOnce(new RateLimitError())
      .mockResolvedValueOnce({ data: 'success' });
    
    const result = await retryWithBackoff(mockFetch);
    expect(mockFetch).toHaveBeenCalledTimes(2);
    expect(result).toEqual({ data: 'success' });
  });
  
  it('should open circuit after threshold', async () => {
    const breaker = new CircuitBreaker(3, 60000);
    const failingFn = () => Promise.reject(new Error('API down'));
    
    // Trigger failures
    for (let i = 0; i < 3; i++) {
      await expect(breaker.execute(failingFn)).rejects.toThrow();
    }
    
    // Circuit should be open
    await expect(breaker.execute(failingFn)).rejects.toThrow('Circuit breaker is OPEN');
  });
});
```

---

## Best Practices

1. **Always log errors** with full context
2. **Set reasonable timeouts** (API: 10s, LLM: 30s)
3. **Limit retry attempts** to 3 maximum
4. **Use circuit breakers** for external services
5. **Checkpoint** every 10-20 operations in batch processes
6. **Monitor** error rates in telemetry
7. **Test failure scenarios** in CI/CD
8. **Provide fallbacks** for critical paths

---

## References

- [Exponential Backoff Algorithm](https://en.wikipedia.org/wiki/Exponential_backoff)
- [Circuit Breaker Pattern](https://martinfowler.com/bliki/CircuitBreaker.html)
- [Aiogram Error Handling](https://docs.aiogram.dev/en/latest/dispatcher/errors.html)
