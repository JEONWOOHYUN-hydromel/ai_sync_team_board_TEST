import { useEffect, useState } from "react";

import { createExpense, fetchExpenses } from "../api/expenseApi.js";

function ExpensePage() {
  const [expenses, setExpenses] = useState([]);
  const [menuName, setMenuName] = useState("Chicken Mayo Bowl");

  const loadExpenses = () => {
    fetchExpenses().then(setExpenses).catch(() => setExpenses([]));
  };

  useEffect(() => {
    loadExpenses();
  }, []);

  const handleCreate = async () => {
    await createExpense({
      user_id: 1,
      menu_name: menuName,
      amount: 8500,
      category: "lunch",
      memo: "Created from frontend draft page",
    });
    loadExpenses();
  };

  return (
    <section>
      <h1>Expenses</h1>
      <div style={formStyle}>
        <input value={menuName} onChange={(event) => setMenuName(event.target.value)} />
        <button onClick={handleCreate}>Add draft expense</button>
      </div>
      {/* TODO: Replace this list with category/monthly statistics once API is implemented. */}
      {expenses.map((expense) => (
        <article key={expense.id} style={cardStyle}>
          <strong>{expense.menu_name}</strong>
          <p>{expense.amount.toLocaleString()} KRW / {expense.category}</p>
          <p>{expense.memo}</p>
        </article>
      ))}
    </section>
  );
}

const formStyle = {
  display: "flex",
  gap: 8,
  marginBottom: 16,
};

const cardStyle = {
  background: "#ffffff",
  border: "1px solid #deded8",
  borderRadius: 8,
  padding: 16,
  marginBottom: 12,
};

export default ExpensePage;
