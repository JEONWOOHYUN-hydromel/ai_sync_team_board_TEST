import { useState } from "react";

import { request } from "../api/client.js";

function AskDocsPage() {
  const [question, setQuestion] = useState("식비 통계 API는 구현되어 있나요?");
  const [answer, setAnswer] = useState(null);

  const handleAsk = async () => {
    const result = await request("/ai/ask-docs", {
      method: "POST",
      body: JSON.stringify({ question }),
    });
    setAnswer(result);
  };

  return (
    <section>
      <h1>Ask Project Docs</h1>
      <textarea
        value={question}
        onChange={(event) => setQuestion(event.target.value)}
        rows={4}
        style={{ width: "100%", marginBottom: 12 }}
      />
      <button onClick={handleAsk}>Ask mock RAG</button>
      {answer && (
        <article style={cardStyle}>
          <h2>Mock Answer</h2>
          <p>{answer.answer}</p>
          <p>Hints: {answer.matched_hints.join(", ") || "none"}</p>
          <p>Sources: {answer.sources.join(", ")}</p>
        </article>
      )}
    </section>
  );
}

const cardStyle = {
  background: "#ffffff",
  border: "1px solid #deded8",
  borderRadius: 8,
  padding: 16,
  marginTop: 16,
};

export default AskDocsPage;
