SecureBank AI Chatbot — Backend
Context-locked banking support chatbot powered by Ollama, with API key authentication.
Ollama runs on your server — clients just call your API.

Quick Start
bash# 1. Install Ollama → https://ollama.com
ollama pull llama3.2

# 2. Install Python packages
pip install -r requirements.txt

# 3. Configure your admin key in .env
#    Open .env and set:  ADMIN_KEY=your-secret-key

# 4. Start the server
python run.py
# → http://localhost:8000
# → Docs: http://localhost:8000/docs

Issue Client API Keys
Create a key
bashcurl -X POST http://your-server:8000/admin/keys \
  -H "X-Admin-Key: your-secret-key" \
  -H "Content-Type: application/json" \
  -d '{"client_name": "Client A"}'
json{
  "api_key": "cb_Abc123...",
  "client_name": "Client A",
  "message": "Give this key to 'Client A'. It won't be shown again."
}
List keys
bashcurl http://your-server:8000/admin/keys \
  -H "X-Admin-Key: your-secret-key"
Revoke a key
bashcurl -X DELETE http://your-server:8000/admin/keys/cb_Abc123... \
  -H "X-Admin-Key: your-secret-key"

Client Integration
Clients need only: your server URL + their API key. No Ollama. No Python. No setup.
Python
pythonimport requests

r = requests.post(
    "http://your-server:8000/api/chat",
    headers={"X-API-Key": "cb_Abc123..."},
    json={"message": "What is the minimum balance for a savings account?", "session_id": "user-1"}
)
print(r.json()["reply"])
JavaScript
javascriptconst res = await fetch("http://your-server:8000/api/chat", {
  method: "POST",
  headers: {
    "X-API-Key": "cb_Abc123...",
    "Content-Type": "application/json"
  },
  body: JSON.stringify({ message: "How do I block my card?", session_id: "user-1" })
});
const { reply } = await res.json();
cURL
bashcurl -X POST http://your-server:8000/api/chat \
  -H "X-API-Key: cb_Abc123..." \
  -H "Content-Type: application/json" \
  -d '{"message": "What are the loan interest rates?", "session_id": "u1"}'

API Reference
MethodEndpointAuth HeaderDescriptionPOST/api/chatX-API-KeySend a messagePOST/api/chat/streamX-API-KeyStreaming response (SSE)POST/api/resetX-API-KeyClear session historyGET/api/health—Ollama status checkPOST/admin/keysX-Admin-KeyCreate a client keyGET/admin/keysX-Admin-KeyList all keysDELETE/admin/keys/:keyX-Admin-KeyRevoke a key
Response format (/api/chat)
json{
  "reply":      "Our personal loan rates range from 10.5% to 18% p.a...",
  "source":     "llm",
  "session_id": "user-1",
  "client":     "Client A"
}
source values: "llm" = answered by model · "validator" = blocked · "error" = Ollama unreachable
Error codes
CodeMeaning401Missing or invalid API key403Invalid admin key422Bad request body

Customise
What to changeWhereBusiness knowledgeapp/core/context.py → KNOWLEDGE_BASEAllowed / blocked topicsapp/core/context.py → ALLOWED_TOPICS / BLOCKED_PHRASESLLM model.env → OLLAMA_MODELBot name / domain label.env → BOT_NAME, CONTEXT_DOMAINMax reply length.env → MAX_TOKENSSession history length.env → MAX_HISTORY

Project Structure
chatbot_backend/
├── app/
│   ├── api/
│   │   ├── admin.py      # Key management endpoints
│   │   ├── chat.py       # Chat endpoints (streaming + standard)
│   │   └── health.py     # Health check endpoint
│   ├── core/
│   │   ├── auth.py       # API key authentication
│   │   ├── config.py     # Settings (loaded from .env)
│   │   └── context.py    # System prompt, allowed topics, knowledge base
│   ├── db/
│   │   └── database.py   # SQLite key storage
│   ├── models/
│   │   └── schemas.py    # Pydantic request/response models
│   └── services/
│       ├── ollama.py     # Ollama API client
│       └── validator.py  # Input validation & quick replies
├── data/
│   └── keys.db           # SQLite database (auto-created)
├── .env                  # Your configuration (not committed)
├── requirements.txt
└── run.py

SecureBank AI Chatbot — Root
A full-stack banking support chatbot with a React frontend and a FastAPI backend powered by a locally-running Ollama LLM.
SecureBank_Chatbot/
├── chatbot_backend/    # FastAPI + Ollama server (Python)
├── chatbot_frontend/   # React + Vite UI
└── start.bat           # One-click launcher (Windows)
Prerequisites

Ollama installed and running
Python 3.10+
Node.js 18+

Getting Started
Windows (one-click)
Double-click start.bat — it starts Ollama, the backend, and the frontend automatically.
Manual
Backend
bashcd chatbot_backend
pip install -r requirements.txt
# Edit .env and set ADMIN_KEY to a secret value
python run.py
Frontend
bashcd chatbot_frontend
npm install
cp .env.example .env
# Edit .env and set VITE_API_KEY to a key created via the admin API
npm run dev
Open http://localhost:5173 in your browser.
Documentation
See chatbot_backend/README.md for the full API reference, customisation options, and deployment notes.
