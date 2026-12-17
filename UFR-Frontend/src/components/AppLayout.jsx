import { Link, useNavigate } from "react-router-dom";
import { useAuth } from "../context/AuthContext";

export default function AppLayout({ children }) {
  const { user, logout } = useAuth();
  const navigate = useNavigate();
  const links = user?.role === "ADMIN"
    ? [["Dashboard", "/dashboard"], ["Users", "/admin/users"]]
    : user?.role === "RESTAURANT"
    ? [["Dashboard", "/dashboard"], ["Food items", "/restaurant/food-items"], ["Donations", "/donations"]]
    : [["Dashboard", "/dashboard"], ["Available food", "/donations"], ["My deliveries", "/deliveries"]];
  return (
    <div className="app-shell">
      <aside className="sidebar">
        <h5 className="brand">FoodShare</h5>
        <p className="small text-secondary">{user?.role}</p>
        {links.map(([name, path]) => <Link key={path} to={path} className="side-link">{name}</Link>)}
        <button className="btn btn-outline-light btn-sm mt-4" onClick={() => { logout(); navigate("/login"); }}>Logout</button>
      </aside>
      <main className="main-area">
        <header className="topbar"><span>Unused Food Redistribution</span><span>{user?.email}</span></header>
        <section className="page-content">{children}</section>
      </main>
    </div>
  );
}
