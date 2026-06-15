import { NavLink, Route, Routes } from "react-router-dom";

import AskDocsPage from "./pages/AskDocsPage.jsx";
import ExpensePage from "./pages/ExpensePage.jsx";
import GroupOrdersPage from "./pages/GroupOrdersPage.jsx";
import HomePage from "./pages/HomePage.jsx";
import MenuRecommendPage from "./pages/MenuRecommendPage.jsx";

const appStyle = {
  fontFamily: "Inter, system-ui, sans-serif",
  margin: 0,
  minHeight: "100vh",
  background: "#f7f7f4",
  color: "#20201d",
};

const navStyle = {
  display: "flex",
  gap: 12,
  alignItems: "center",
  padding: "16px 24px",
  borderBottom: "1px solid #deded8",
  background: "#ffffff",
};

const linkStyle = ({ isActive }) => ({
  color: isActive ? "#0b6b58" : "#44443f",
  fontWeight: isActive ? 700 : 500,
  textDecoration: "none",
});

function App() {
  return (
    <div style={appStyle}>
      <nav style={navStyle}>
        <strong>Campus Meal Mate</strong>
        <NavLink to="/" style={linkStyle}>Home</NavLink>
        <NavLink to="/recommend" style={linkStyle}>Recommend</NavLink>
        <NavLink to="/group-orders" style={linkStyle}>Group Orders</NavLink>
        <NavLink to="/expenses" style={linkStyle}>Expenses</NavLink>
        <NavLink to="/ask-docs" style={linkStyle}>Ask Docs</NavLink>
      </nav>
      <main style={{ maxWidth: 1040, margin: "0 auto", padding: 24 }}>
        <Routes>
          <Route path="/" element={<HomePage />} />
          <Route path="/recommend" element={<MenuRecommendPage />} />
          <Route path="/group-orders" element={<GroupOrdersPage />} />
          <Route path="/expenses" element={<ExpensePage />} />
          <Route path="/ask-docs" element={<AskDocsPage />} />
        </Routes>
      </main>
    </div>
  );
}

export default App;
