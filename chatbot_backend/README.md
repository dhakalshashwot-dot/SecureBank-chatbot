# SecureBank FastAPI Chatbot

Context-locked banking support chatbot with API key auth.
Ollama runs on **your server** — clients just call your API.

---

## Your Server Setup

```bash
# 1. Install Ollama → https://ollama.com
ollama pull phi3:mini

# 2. Install Python packages
pip install -r requirements.txt

# 3. Set your admin key in .env
ADMIN_KEY=my-secret-admin-key

# 4. Start
python run.py
# → http://localhost:8000
# → Docs: http://localhost:8000/docs
```

---

## Give Clients Their Key

### Create a key
```bash
curl -X POST http://your-server:8000/admin/keys \
  -H "X-Admin-Key: my-secret-admin-key" \
  -H "Content-Type: application/json" \
  -d '{"client_name": "Client A"}'
```
```json
{
  "api_key": "cb_Abc123...",
  "client_name": "Client A",
  "message": "Give this key to 'Client A'. It won't be shown again."
}
```

### List keys
```bash
curl http://your-server:8000/admin/keys \
  -H "X-Admin-Key: my-secret-admin-key"
```

### Revoke a key
```bash
curl -X DELETE http://your-server:8000/admin/keys/cb_Abc123... \
  -H "X-Admin-Key: my-secret-admin-key"
```

---

## Client Integration

Clients need only: **your server URL** + **their API key**.
No Ollama. No Python. No setup.

### Python
```python
import requests

r = requests.post(
    "http://your-server:8000/api/chat",
    headers={"X-API-Key": "cb_Abc123..."},
    json={"message": "What is the minimum balance for a savings account?", "session_id": "user-1"}
)
print(r.json()["reply"])
```

### JavaScript
```javascript
const res = await fetch("http://your-server:8000/api/chat", {
  method: "POST",
  headers: {
    "X-API-Key": "cb_Abc123...",
    "Content-Type": "application/json"
  },
  body: JSON.stringify({ message: "How do I block my card?", session_id: "user-1" })
});
const { reply } = await res.json();
```

### cURL
```bash
curl -X POST http://your-server:8000/api/chat \
  -H "X-API-Key: cb_Abc123..." \
  -H "Content-Type: application/json" \
  -d '{"message": "What are the loan interest rates?", "session_id": "u1"}'
```

---

## API Reference

| Method | Endpoint         | Header        | Description            |
|--------|------------------|---------------|------------------------|
| POST   | /api/chat        | X-API-Key     | Send a message         |
| POST   | /api/reset       | X-API-Key     | Clear session history  |
| GET    | /api/health      | —             | Ollama status check    |
| POST   | /admin/keys      | X-Admin-Key   | Create a client key    |
| GET    | /admin/keys      | X-Admin-Key   | List all keys          |
| DELETE | /admin/keys/:key | X-Admin-Key   | Revoke a key           |

### Response format
```json
{
  "reply":      "Our personal loan rates range from 10.5% to 18% p.a...",
  "source":     "llm",
  "session_id": "user-1",
  "client":     "Client A"
}
```
`source` values: `"llm"` = answered by model · `"validator"` = blocked · `"error"` = Ollama unreachable

### Error codes
| Code | Meaning                      |
|------|------------------------------|
| 401  | Missing or invalid API key   |
| 403  | Invalid admin key            |
| 422  | Bad request body             |

---

## Customise

| What to change             | Where                          |
|----------------------------|--------------------------------|
| Business knowledge         | `app/core/context.py` → `KNOWLEDGE_BASE` |
| Allowed / blocked topics   | `app/core/context.py` → `ALLOWED_TOPICS` / `BLOCKED_PHRASES` |
| LLM model                  | `.env` → `OLLAMA_MODEL`        |
| Bot name / domain label    | `.env` → `BOT_NAME`, `CONTEXT_DOMAIN` |
| Max reply length           | `.env` → `MAX_TOKENS`          |