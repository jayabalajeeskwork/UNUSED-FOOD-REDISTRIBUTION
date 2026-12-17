
import { useEffect, useState } from "react";
import AppLayout from "../components/AppLayout";
import api from "../services/api";

export default function FoodItems() {
  const [items, setItems] = useState([]);
  const [form, setForm] = useState({
    name: "",
    category: "",
    default_unit: "plates"
  });
  const [message, setMessage] = useState("");
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  async function load() {
    const response = await api.get("/restaurants/food-items/");
    setItems(response.data.results || response.data);
  }

  useEffect(() => {
    load().catch(error => {
      console.error(error);
      setError("Unable to load food items.");
    });
  }, []);

  async function submit(e) {
    e.preventDefault();
    setMessage("");
    setError("");
    setLoading(true);

    try {
      await api.post("/restaurants/food-items/", form);

      setForm({
        name: "",
        category: "",
        default_unit: "plates"
      });

      setMessage("Food item saved successfully.");
      await load();

    } catch (error) {
      console.error("Food item error:", error.response?.data || error);

      const data = error.response?.data;
      setError(
        typeof data === "string"
          ? data
          : data?.detail || JSON.stringify(data) || "Unable to save food item."
      );
    } finally {
      setLoading(false);
    }
  }

  return (
    <AppLayout>
      <h2>Saved food items</h2>

      <div className="panel my-3">
        <form onSubmit={submit} className="row g-2">

          <div className="col-md-5">
            <input
              className="form-control"
              placeholder="Food name"
              value={form.name}
              onChange={e => setForm({ ...form, name: e.target.value })}
              required
            />
          </div>

          <div className="col-md-3">
            <input
              className="form-control"
              placeholder="Category"
              value={form.category}
              onChange={e => setForm({ ...form, category: e.target.value })}
            />
          </div>

          <div className="col-md-2">
            <input
              className="form-control"
              placeholder="Unit"
              value={form.default_unit}
              onChange={e => setForm({ ...form, default_unit: e.target.value })}
            />
          </div>

          <div className="col-md-2">
            <button className="btn btn-success w-100" disabled={loading}>
              {loading ? "Saving..." : "Save"}
            </button>
          </div>

        </form>

        {message && <p className="text-success mt-2">{message}</p>}
        {error && <p className="text-danger mt-2">{error}</p>}
      </div>

      <div className="panel">
        {items.map(item => (
          <div className="border-bottom py-2" key={item.id}>
            {item.name}
            <span className="text-secondary">
              ({item.category || "No category"})
            </span>
          </div>
        ))}

        {items.length === 0 && <p>No food items available.</p>}
      </div>
    </AppLayout>
  );
}
