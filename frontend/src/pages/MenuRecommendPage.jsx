import { useEffect, useState } from "react";

import { fetchMenus, recommendMenus } from "../api/menuApi.js";

function MenuRecommendPage() {
  const [menus, setMenus] = useState([]);
  const [recommendations, setRecommendations] = useState([]);
  const [status, setStatus] = useState("loading");

  useEffect(() => {
    fetchMenus()
      .then((data) => {
        setMenus(data);
        setStatus("ready");
      })
      .catch(() => setStatus("error"));
  }, []);

  const handleRecommend = async () => {
    const result = await recommendMenus({
      mood: "warm",
      budget: 9000,
      dietary_tags: ["rice"],
    });
    setRecommendations(result);
  };

  return (
    <section>
      <h1>Menu Recommendation</h1>
      <button onClick={handleRecommend}>Get mock recommendation</button>
      <h2>Available Menus</h2>
      {status === "loading" && <p>Loading menus...</p>}
      {status === "error" && <p>Backend connection failed.</p>}
      <ul>
        {menus.map((menu) => (
          <li key={menu.id}>
            {menu.name} - {menu.price.toLocaleString()} KRW / {menu.vendor}
          </li>
        ))}
      </ul>
      <h2>Recommended</h2>
      {/* TODO: Add fallback message when recommendations are empty. */}
      {recommendations.map((item) => (
        <article key={item.menu.id} style={cardStyle}>
          <strong>{item.menu.name}</strong>
          <p>Score: {item.score}</p>
          <p>{item.reason}</p>
        </article>
      ))}
    </section>
  );
}

const cardStyle = {
  background: "#ffffff",
  border: "1px solid #deded8",
  borderRadius: 8,
  padding: 16,
  marginBottom: 12,
};

export default MenuRecommendPage;
