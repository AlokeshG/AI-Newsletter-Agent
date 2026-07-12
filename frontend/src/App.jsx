import { useState } from "react";
import "./App.css";

function App() {
  const [newsletter, setNewsletter] = useState("");
  const [review, setReview] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const generateNewsletter = async () => {
    setLoading(true);
    setError("");
    setNewsletter("");
    setReview("");

    try {
      const response = await fetch("http://127.0.0.1:5000/generate", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
      });

      if (!response.ok) {
        throw new Error("Failed to generate newsletter.");
      }

      const data = await response.json();

      setNewsletter(data.newsletter);
      setReview(data.review);
    } catch (err) {
      setError(err.message);
    }

    setLoading(false);
  };

  return (
    <div
      style={{
        maxWidth: "1000px",
        margin: "40px auto",
        padding: "20px",
        fontFamily: "Arial",
      }}
    >
      <h1 style={{ textAlign: "center" }}>
        🤖 AI Newsletter Agent
      </h1>

      <p style={{ textAlign: "center" }}>
        Generate a Weekly AI Newsletter using LangGraph + Gemini
      </p>

      <div style={{ textAlign: "center", marginTop: "30px" }}>
        <button
          onClick={generateNewsletter}
          style={{
            padding: "12px 30px",
            fontSize: "18px",
            backgroundColor: "#2563eb",
            color: "white",
            border: "none",
            borderRadius: "8px",
            cursor: "pointer",
          }}
        >
          Generate Newsletter
        </button>
      </div>

      {loading && (
        <h3 style={{ textAlign: "center", marginTop: "30px" }}>
          Generating Newsletter...
        </h3>
      )}

      {error && (
        <p
          style={{
            color: "red",
            textAlign: "center",
            marginTop: "20px",
          }}
        >
          {error}
        </p>
      )}

      {newsletter && (
        <div
          style={{
            marginTop: "40px",
            padding: "20px",
            border: "1px solid #ddd",
            borderRadius: "10px",
          }}
        >
          <h2>📰 Newsletter</h2>

          <pre
            style={{
              whiteSpace: "pre-wrap",
              fontFamily: "inherit",
            }}
          >
            {newsletter}
          </pre>
        </div>
      )}

      {review && (
        <div
          style={{
            marginTop: "30px",
            padding: "20px",
            border: "1px solid green",
            borderRadius: "10px",
          }}
        >
          <h2>✅ Review</h2>

          <pre
            style={{
              whiteSpace: "pre-wrap",
              fontFamily: "inherit",
            }}
          >
            {review}
          </pre>
        </div>
      )}
    </div>
  );
}

export default App;