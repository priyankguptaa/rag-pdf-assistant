import { useEffect, useState } from "react";
import "./App.css";

const API_URL = import.meta.env.VITE_API_URL || "http://127.0.0.1:8000";

function App() {
  const [documents, setDocuments] = useState([]);
  const [file, setFile] = useState(null);
  const [uploading, setUploading] = useState(false);
  const [question, setQuestion] = useState("");
  const [messages, setMessages] = useState([]);
  const [asking, setAsking] = useState(false);
  const [error, setError] = useState("");

  const fetchDocuments = async () => {
    try {
      const response = await fetch(`${API_URL}/documents/`);
      if (!response.ok) throw new Error("Could not load documents.");
      const data = await response.json();
      setDocuments(data.documents || []);
    } catch (err) {
      setError(err.message);
    }
  };

  useEffect(() => {
    fetchDocuments();
  }, []);

  const handleUpload = async (e) => {
    e.preventDefault();

    if (!file) {
      setError("Please select a PDF first.");
      return;
    }

    setUploading(true);
    setError("");

    try {
      const formData = new FormData();
      formData.append("file", file);

      const response = await fetch(`${API_URL}/documents/upload`, {
        method: "POST",
        body: formData,
      });

      const data = await response.json();
      if (!response.ok) throw new Error(data.detail || "Upload failed.");

      setFile(null);
      e.target.reset();
      await fetchDocuments();

      setMessages((prev) => [
        ...prev,
        {
          role: "assistant",
          content: `Successfully uploaded ${data.filename}. ${data.total_chunks} text chunks processed.`,
        },
      ]);
    } catch (err) {
      setError(err.message);
    } finally {
      setUploading(false);
    }
  };

  const handleAsk = async (e) => {
    e.preventDefault();

    const currentQuestion = question.trim();
    if (!currentQuestion) return;

    setMessages((prev) => [
      ...prev,
      { role: "user", content: currentQuestion },
    ]);
    setQuestion("");
    setAsking(true);
    setError("");

    try {
      const response = await fetch(`${API_URL}/chat/`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ question: currentQuestion }),
      });

      const data = await response.json();
      if (!response.ok) throw new Error(data.detail || "Failed to get answer.");

      setMessages((prev) => [
        ...prev,
        {
          role: "assistant",
          content: data.answer,
          sources: data.sources || [],
        },
      ]);
    } catch (err) {
      setError(err.message);
    } finally {
      setAsking(false);
    }
  };

  return (
    <div className="app">
      <header className="header">
        <div>
          <h1>DocuMind AI</h1>
          <p>Your personal PDF research assistant</p>
        </div>
        <span className="status">● AI Assistant</span>
      </header>

      <main className="layout">
        <aside className="sidebar">
          <section className="panel">
            <h2>Upload PDF</h2>
            <p className="muted">Add a document to your knowledge base.</p>

            <form onSubmit={handleUpload}>
              <input
                type="file"
                accept=".pdf,application/pdf"
                onChange={(e) => setFile(e.target.files[0] || null)}
              />

              {file && <p className="selected-file">{file.name}</p>}

              <button className="primary-button" disabled={uploading}>
                {uploading ? "Uploading..." : "Upload Document"}
              </button>
            </form>
          </section>

          <section className="panel documents-panel">
            <div className="section-heading">
              <h2>My Documents</h2>
              <span className="count">{documents.length}</span>
            </div>

            {documents.length === 0 ? (
              <p className="muted">No documents uploaded yet.</p>
            ) : (
              <ul className="document-list">
                {documents.map((doc, index) => (
                  <li key={`${doc.filename}-${index}`}>
                    <span className="pdf-icon">PDF</span>
                    <span className="document-name">{doc.filename}</span>
                  </li>
                ))}
              </ul>
            )}

            <button className="refresh-button" onClick={fetchDocuments}>
              Refresh documents
            </button>
          </section>
        </aside>

        <section className="chat-panel">
          <div className="chat-heading">
            <div>
              <h2>Chat with your documents</h2>
              <p className="muted">Ask questions based on your uploaded PDFs.</p>
            </div>
          </div>

          <div className="messages">
            {messages.length === 0 ? (
              <div className="welcome">
                <div className="welcome-icon">✦</div>
                <h2>How can I help you?</h2>
                <p>Upload a PDF and ask me anything about its contents.</p>
              </div>
            ) : (
              messages.map((message, index) => (
                <div className={`message ${message.role}`} key={index}>
                  <div className="message-label">
                    {message.role === "user" ? "You" : "AI Assistant"}
                  </div>
                  <div className="message-content">
                    {message.content}
                  </div>

                  {message.sources?.length > 0 && (
                    <div className="sources">
                      <strong>Sources</strong>
                      {message.sources.map((source, sourceIndex) => (
                        <span key={sourceIndex}>
                          {source.filename} · Page {source.page}
                        </span>
                      ))}
                    </div>
                  )}
                </div>
              ))
            )}

            {asking && <div className="loading">AI is thinking...</div>}
          </div>

          <form className="chat-form" onSubmit={handleAsk}>
            <input
              type="text"
              value={question}
              onChange={(e) => setQuestion(e.target.value)}
              placeholder="Ask something about your documents..."
              disabled={asking}
            />
            <button className="primary-button" disabled={asking || !question.trim()}>
              {asking ? "..." : "Send"}
            </button>
          </form>
        </section>
      </main>

      {error && (
        <div className="error-message">
          {error}
          <button onClick={() => setError("")}>×</button>
        </div>
      )}
    </div>
  );
}

export default App;
