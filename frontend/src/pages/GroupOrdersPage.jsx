import { useEffect, useState } from "react";

import { fetchGroupOrders, joinGroupOrder } from "../api/groupOrderApi.js";

function GroupOrdersPage() {
  const [orders, setOrders] = useState([]);
  const [message, setMessage] = useState("");

  useEffect(() => {
    fetchGroupOrders().then(setOrders).catch(() => setMessage("Failed to load group orders."));
  }, []);

  const handleJoin = async (orderId) => {
    const result = await joinGroupOrder(orderId, { user_id: 1, message: "Joining from frontend mock" });
    setMessage(result.note);
  };

  return (
    <section>
      <h1>Group Orders</h1>
      {message && <p>{message}</p>}
      {orders.map((order) => (
        <article key={order.id} style={cardStyle}>
          <h2>{order.title}</h2>
          <p>
            Participants: {order.participant_ids.length}/{order.max_participants}
          </p>
          <p>Status: {order.status}</p>
          <button onClick={() => handleJoin(order.id)}>Join</button>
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

export default GroupOrdersPage;
