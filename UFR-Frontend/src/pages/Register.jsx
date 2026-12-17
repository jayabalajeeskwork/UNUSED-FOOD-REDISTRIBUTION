
import { useState } from "react";
import { Link, useParams } from "react-router-dom";
import api from "../services/api";

export default function Register() {
  const { role } = useParams();
  const backendRole = role === "restaurant" ? "RESTAURANT" : "VOLUNTEER";

  const [form, setForm] = useState({
    username: "",
    email: "",
    password: "",
    first_name: "",
    last_name: "",
    phone: "",
    restaurant_name: "",
    owner_name: "",
    address: "",
    city: "",
    district: "",
    state: "Tamil Nadu",
    pincode: "",
    restaurant_type: "Restaurant",
    fssai_number: ""
  });

  const [message, setMessage] = useState("");
  const [error, setError] = useState("");

  function handleChange(e) {
    setForm({ ...form, [e.target.name]: e.target.value });
  }

  async function submit(e) {
    e.preventDefault();
    setError("");
    setMessage("");

    try {
      const response = await api.post(
        `/accounts/register/${backendRole}/`,
        form
      );
      setMessage(response.data.message);
    } catch (err) {
      const data = err.response?.data;
      setError(
        data
          ? Object.entries(data)
              .map(([key, value]) => `${key}: ${Array.isArray(value) ? value.join(", ") : value}`)
              .join(" ")
          : "Registration failed."
      );
    }
  }

  const fields = [
    ["first_name", "First name", "text"],
    ["last_name", "Last name", "text"],
    ["username", "Username", "text"],
    ["email", "Email", "email"],
    ["phone", "Phone number", "tel"],
    ["password", "Password", "password"]
  ];

  return (
    <div className="auth-page">
      <form className="auth-card" onSubmit={submit}>
        <h2>
          {role === "restaurant"
            ? "Restaurant registration"
            : "Volunteer registration"}
        </h2>

        <p className="text-secondary">
          Your account will be reviewed by an administrator.
        </p>

        {message && <div className="alert alert-success">{message}</div>}
        {error && <div className="alert alert-danger">{error}</div>}

        {fields.map(([name, label, type]) => (
          <div className="mb-3" key={name}>
            <label className="form-label">{label}</label>
            <input
              className="form-control"
              name={name}
              type={type}
              value={form[name]}
              onChange={handleChange}
              required
            />
          </div>
        ))}

        {backendRole === "RESTAURANT" && (
          <>
            <h5 className="mt-4">Restaurant details</h5>

            {[
              ["restaurant_name", "Restaurant name"],
              ["owner_name", "Owner name"],
              ["address", "Full address"],
              ["city", "City"],
              ["district", "District"],
              ["state", "State"],
              ["pincode", "Pincode"],
              ["restaurant_type", "Restaurant type"],
              ["fssai_number", "FSSAI number"]
            ].map(([name, label]) => (
              <div className="mb-3" key={name}>
                <label className="form-label">{label}</label>
                <input
                  className="form-control"
                  name={name}
                  value={form[name]}
                  onChange={handleChange}
                  required={!["fssai_number"].includes(name)}
                />
              </div>
            ))}
          </>
        )}

        <button className="btn btn-success w-100">
          Submit registration
        </button>

        <p className="mt-3 mb-0">
          Already registered? <Link to="/login">Login</Link>
        </p>
      </form>
    </div>
  );
}
