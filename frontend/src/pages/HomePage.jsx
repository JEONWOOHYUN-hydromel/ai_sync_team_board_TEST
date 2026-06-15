function HomePage() {
  return (
    <section>
      <h1>Campus Meal Mate</h1>
      <p>오늘 메뉴 추천, 공동 주문 모집, 식비 기록을 한 곳에서 관리하는 캠퍼스 식사 도우미입니다.</p>
      <div style={{ display: "grid", gridTemplateColumns: "repeat(3, minmax(0, 1fr))", gap: 16 }}>
        <article style={panelStyle}>
          <h2>Done</h2>
          <p>FastAPI skeleton, menu list, recommendation mock, group order list.</p>
        </article>
        <article style={panelStyle}>
          <h2>In Progress</h2>
          <p>Expense creation, join validation, frontend API wiring.</p>
        </article>
        <article style={panelStyle}>
          <h2>TODO</h2>
          <p>JWT auth, expense statistics, RAG embedding, notifications.</p>
        </article>
      </div>
    </section>
  );
}

const panelStyle = {
  background: "#ffffff",
  border: "1px solid #deded8",
  borderRadius: 8,
  padding: 16,
};

export default HomePage;
