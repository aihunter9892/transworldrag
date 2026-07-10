import { useRef, useState } from "react";
import "./App.css";

const API_BASE = "http://localhost:8000";

function App() {
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState("");
  const [asking, setAsking] = useState(false);
  const [ingesting, setIngesting] = useState(false);
  const [status, setStatus] = useState("");
  const fileInputRef = useRef(null);

  async function handleIngest(e) {
    const file = e.target.files[0];
    if (!file) return;
    setIngesting(true);
    setStatus("");
    try {
      const form = new FormData();
      form.append("file", file);
      const res = await fetch(`${API_BASE}/ingest`, { method: "POST", body: form });
      if (!res.ok) throw new Error(await res.text());
      setStatus(`Ingested ${file.name}`);
    } catch (err) {
      setStatus(`Error: ${err.message}`);
    } finally {
      setIngesting(false);
      if (fileInputRef.current) fileInputRef.current.value = "";
    }
  }

  async function handleAsk(e) {
    e.preventDefault();
    const question = input.trim();
    if (!question || asking) return;

    setMessages((m) => [...m, { role: "user", content: question }]);
    setInput("");
    setAsking(true);

    try {
      const res = await fetch(`${API_BASE}/query`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ question }),
      });
      if (!res.ok) throw new Error(await res.text());
      const data = await res.json();
      setMessages((m) => [...m, { role: "assistant", content: data.answer }]);
    } catch (err) {
      setMessages((m) => [...m, { role: "assistant", content: `Error: ${err.message}` }]);
    } finally {
      setAsking(false);
    }
  }

  return (
    <div className="app">
      <aside className="sidebar">
        <div className="brand">
          <span className="brand-mark" aria-hidden="true" />
          <h2>TW RAG</h2>
        </div>
        <p className="subtitle">Jina · Pinecone · Gemini</p>

        <label className={`upload-btn ${ingesting ? "is-busy" : ""}`}>
          <span className={`upload-spinner ${ingesting ? "spin" : ""}`} aria-hidden="true" />
          {ingesting ? "Ingesting…" : "Upload PDF"}
          <input
            ref={fileInputRef}
            type="file"
            accept="application/pdf"
            onChange={handleIngest}
            disabled={ingesting}
            hidden
          />
        </label>
        {status && <p className="status status-in">{status}</p>}
      </aside>

      <main className="chat">
        <div className="messages">
          {messages.length === 0 && (
            <div className="empty">Upload a PDF, then ask a question below.</div>
          )}
          {messages.map((m, i) => (
            <div key={i} className={`bubble ${m.role} bubble-in`}>
              {m.content}
            </div>
          ))}
          {asking && (
            <div className="bubble assistant bubble-in thinking">
              <span className="dot" />
              <span className="dot" />
              <span className="dot" />
            </div>
          )}
        </div>

        <form className="input-row" onSubmit={handleAsk}>
          <input
            type="text"
            value={input}
            onChange={(e) => setInput(e.target.value)}
            placeholder="Ask a question about your documents"
          />
          <button type="submit" disabled={asking}>
            Send
          </button>
        </form>
      </main>
    </div>
  );
}

export default App;
