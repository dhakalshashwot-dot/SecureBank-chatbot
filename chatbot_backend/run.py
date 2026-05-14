# run.py
import uvicorn

if __name__ == "__main__":
    print("\n" + "═" * 48)
    print("  Ollama Chatbot API — context locked")
    print("═" * 48)
    print("  Open in browser → http://127.0.0.1:8000")
    print("  API Docs        → http://127.0.0.1:8000/docs")
    print("  Health check    → http://127.0.0.1:8000/api/health")
    print("═" * 48 + "\n")
    uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=True)
