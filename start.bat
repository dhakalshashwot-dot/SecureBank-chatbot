@echo off
echo Starting Ollama...
start "" ollama serve

echo Starting FastAPI backend...
start "" cmd /k "cd C:\Projects\SecureBank_Chatbot\chatbot_backend && python run.py"

echo Starting Frontend...
start "" cmd /k "cd C:\Projects\SecureBank_Chatbot\chatbot_frontend && npm run dev"

echo All servers started!
