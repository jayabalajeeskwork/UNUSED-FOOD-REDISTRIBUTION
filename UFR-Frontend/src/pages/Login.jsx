import { useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import { useAuth } from "../context/AuthContext";

export default function Login() {
  const [form, setForm] = useState({ username: "", password: "" });
  const [error, setError] = useState("");
  const { login } = useAuth();
  const navigate = useNavigate();

  async function handleSubmit(e) {
    e.preventDefault();
    setError("");
    try {
      await login(form.username, form.password);
      navigate("/dashboard");
    } catch (err) {
      setError(err.response?.data?.detail || err.response?.data?.non_field_errors?.[0] || "Login failed.");
    }
  }

  return (
    <div className="auth-page">
      <form className="auth-card" onSubmit={handleSubmit}>
        <h2>FoodShare</h2>
        <p className="text-secondary">Sign in to your account</p>
        {error && <div className="alert alert-danger">{error}</div>}
        <label className="form-label">Email or username</label>
        <input className="form-control mb-3" value={form.username} onChange={e => setForm({...form, username:e.target.value})} required />
        <label className="form-label">Password</label>
        <input type="password" className="form-control mb-4" value={form.password} onChange={e => setForm({...form, password:e.target.value})} required />
        <button className="btn btn-success w-100">Login</button>
        <div className="mt-3 small">New restaurant? <Link to="/register/restaurant">Register</Link></div>
        <div className="small">Volunteer? <Link to="/register/volunteer">Register</Link></div>
      </form>
    </div>
  );
}
