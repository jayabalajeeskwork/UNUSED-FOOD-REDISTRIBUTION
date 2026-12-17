import { useEffect, useState } from "react";
import AppLayout from "../components/AppLayout";
import api from "../services/api";
import { useAuth } from "../context/AuthContext";

export default function Donations() {
  const { user } = useAuth();
  const [items, setItems] = useState([]);
  const [error, setError] = useState("");
  useEffect(() => { api.get("/donations/").then(r=>setItems(r.data)).catch(e=>setError("Unable to load donations.")); }, []);
  return <AppLayout><h2>{user.role === "RESTAURANT" ? "My donations" : "Available food donations"}</h2>
    {error && <div className="alert alert-danger">{error}</div>}
    <div className="row g-3 mt-1">{items.map(d=><div className="col-12 col-md-6 col-xl-4" key={d.id}>
      <div className="panel h-100"><span className="badge text-bg-success">{d.status}</span><h5 className="mt-2">{d.title}</h5>
        <p className="text-secondary">{d.restaurant_name}</p><p>{d.city}, {d.district} - {d.pincode}</p>
        <p className="small">Expires: {new Date(d.expires_at).toLocaleString()}</p>
        <ul>{d.items?.map(i=><li key={i.id}>{i.food_name}: {i.quantity} {i.unit}</li>)}</ul>
      </div>
    </div>)}</div>
  </AppLayout>;
}
