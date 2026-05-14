import { useEffect, useRef, useState } from "react";

const QUICK = [
  "Check my balance",
  "Block my card",
  "Loan interest rates",
  "Contact support"
];

// Read API key from Vite env variable (set VITE_API_KEY in your .env file)
const API_KEY = import.meta.env.VITE_API_KEY ?? "";

export default function ChatUI() {

  const SESSION =
    useRef(
      "sess_" + Math.random().toString(36).slice(2)
    ).current;

  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState("");
  const [loading, setLoading] = useState(false);
  const [ollama, setOllama] = useState("Checking...");
  const msgsRef = useRef(null);

  function nowTime() {
    return new Date().toLocaleTimeString([], {
      hour: "2-digit",
      minute: "2-digit"
    });
  }

  async function checkHealth() {
    try {
      const r = await fetch("/api/health");
      const d = await r.json();
      if (d.ollama === "connected") {
        setOllama(`Connected · ${d.model}`);
      } else {
        setOllama("Not running");
      }
    } catch {
      setOllama("Server unreachable");
    }
  }

  useEffect(() => {
    checkHealth();
    const i = setInterval(checkHealth, 15000);
    return () => clearInterval(i);
  }, []);

  useEffect(() => {
    setTimeout(() => {
      setMessages([
        {
          sender: "bot",
          text: `Hi! 👋 I'm your SecureBank assistant.\n\nI can help with:\n• Accounts\n• Cards\n• Transfers\n• Loans\n• Banking support`,
          time: nowTime()
        }
      ]);
    }, 300);
  }, []);

  useEffect(() => {
    if (msgsRef.current) {
      msgsRef.current.scrollTop = msgsRef.current.scrollHeight;
    }
  }, [messages]);

  async function sendMessage(text = input) {
    if (!text.trim() || loading) return;

    const userMsg = { sender: "user", text, time: nowTime() };

    // FIX 1: capture the correct bot message index *before* any setState calls
    let botIndex;

    setMessages(prev => {
      botIndex = prev.length + 1; // user msg at prev.length, bot at prev.length + 1
      return [...prev, userMsg, { sender: "bot", text: "", time: nowTime() }];
    });

    setInput("");
    setLoading(true);

    try {
      const resp = await fetch("/api/chat/stream", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          // FIX 2: include the API key header the backend requires
          ...(API_KEY && { "X-API-Key": API_KEY })
        },
        body: JSON.stringify({ message: text, session_id: SESSION })
      });

      if (!resp.ok) {
        throw new Error(`HTTP ${resp.status}`);
      }

      const reader = resp.body.getReader();
      const decoder = new TextDecoder();
      let botText = "";

      while (true) {
        const { done, value } = await reader.read();
        if (done) break;

        const chunk = decoder.decode(value);
        const lines = chunk.split("\n");

        for (const line of lines) {
          if (line.startsWith("data: ")) {
            try {
              const data = JSON.parse(line.slice(6));
              if (data.token) {
                botText += data.token;
                // FIX 1 (cont): botIndex is now reliably set
                setMessages(prev => {
                  const updated = [...prev];
                  if (updated[botIndex]) {
                    updated[botIndex] = { ...updated[botIndex], text: botText };
                  }
                  return updated;
                });
              }
            } catch {}
          }
        }
      }

    } catch (err) {
      setMessages(prev => [
        ...prev,
        {
          sender: "bot",
          text: `Connection error — ${err.message || "is the server running?"}`,
          time: nowTime(),
          error: true
        }
      ]);
    }

    setLoading(false);
  }

  return (
    <div className="wrap">

      <div className="header">
        <div className="h-avatar">🏦</div>
        <div className="h-info">
          <h2>SecureBank AI</h2>
          <div className="h-sub">
            <div className="dot"></div>
            llama3 · streaming
          </div>
        </div>
        <div className="h-right">
          <span className="badge">Banking</span>
        </div>
      </div>

      <div className="status-bar">
        <span>Ollama:</span>
        <span>{ollama}</span>
      </div>

      <div className="banner">
        🔒 Secure AI Banking Assistant
      </div>

      <div className="messages" ref={msgsRef}>

        <div className="divider">Today</div>

        {messages.map((m, i) => {
          const isEmptyBotPlaceholder = m.sender === "bot" && m.text === "" && loading && i === messages.length - 1;
          if (isEmptyBotPlaceholder) return null;

          return (
            <div key={i} className={`row ${m.sender}`}>
              <div className={`av ${m.sender}`}>
                {m.sender === "bot" ? "🏦" : "U"}
              </div>
              <div className="col">
                <div className={`bubble ${m.error ? "error" : m.sender}`}>
                  {m.text}
                </div>
                <div className="ts">{m.time}</div>
              </div>
            </div>
          );
        })}

        {loading && (
          <div className="row bot">
            <div className="av bot">🏦</div>
            <div className="thinking-bubble">
              <span></span>
              <span></span>
              <span></span>
            </div>
          </div>
        )}

      </div>

      <div className="input-area">
        <div className="qr-wrap">
          {QUICK.map(q => (
            <button
              key={q}
              className="qr"
              onClick={() => sendMessage(q)}
              disabled={loading}
            >
              {q}
            </button>
          ))}
        </div>
        <div className="input-row">
          <input
            id="msg"
            type="text"
            placeholder="Ask a banking question..."
            value={input}
            onChange={(e) => setInput(e.target.value)}
            onKeyDown={(e) => {
              if (e.key === "Enter") sendMessage();
            }}
            disabled={loading}
          />
          <button
            className="send"
            onClick={() => sendMessage()}
            disabled={loading}
          >
            ➤
          </button>
        </div>
        <div className="hint">⚡ Streaming · Local AI</div>
      </div>

    </div>
  );
}
