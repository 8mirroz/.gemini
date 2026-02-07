# API Integration Specification Template

**Feature**: [Feature Name]  
**Owner**: [Team/Person]  
**Status**: Draft | Review | Approved  
**Created**: [Date]

---

## 1. Overview

Brief description of what this API integration accomplishes and why it's needed.

**Business Value**:
- [Key benefit 1]
- [Key benefit 2]

---

## 2. API Endpoints

### 2.1. [Endpoint Name]

**Method**: `POST | GET | PUT | DELETE`  
**URL**: `https://api.example.com/v1/resource`

**Request Headers**:
```json
{
  "Authorization": "Bearer {TOKEN}",
  "Content-Type": "application/json"
}
```

**Request Body** (if applicable):
```json
{
  "field1": "string",
  "field2": 123
}
```

**Response (Success - 200)**:
```json
{
  "status": "success",
  "data": {
    "id": "abc123",
    "created_at": "2026-02-07T12:00:00Z"
  }
}
```

**Response (Error - 4xx/5xx)**:
```json
{
  "error": "error_code",
  "message": "Human-readable error description"
}
```

---

## 3. Authentication

**Type**: API Key | OAuth 2.0 | JWT  
**Storage**: Environment variable `API_KEY_NAME`

**Example**:
```python
headers = {"Authorization": f"Bearer {os.getenv('API_KEY_NAME')}"}
```

---

## 4. Rate Limits

- **Limit**: 100 requests/minute
- **Strategy**: Exponential backoff with retry
- **Fallback**: Queue requests or use alternate endpoint

---

## 5. Error Handling

| Error Code | Meaning | Action |
|------------|---------|--------|
| 400 | Bad Request | Validate input before sending |
| 401 | Unauthorized | Refresh auth token |
| 429 | Rate Limit | Retry with exponential backoff |
| 500 | Server Error | Log and alert ops team |

---

## 6. Data Models

```python
from dataclasses import dataclass

@dataclass
class ResourceModel:
    id: str
    name: str
    created_at: str
    status: str
```

---

## 7. Acceptance Criteria

- [ ] Successfully authenticate with API
- [ ] Handle all documented error cases
- [ ] Implement rate limiting logic
- [ ] Log all API calls for debugging
- [ ] Add unit tests with >80% coverage
- [ ] Integration test with staging endpoint

---

## 8. Security Considerations

- **Secrets Management**: Store API keys in `.env`, never commit to git
- **Data Privacy**: Ensure GDPR/compliance for user data
- **HTTPS Only**: All requests over TLS 1.2+

---

## 9. References

- API Documentation: [Link]
- Support Contact: [Email/Slack]
- Postman Collection: [Link]
