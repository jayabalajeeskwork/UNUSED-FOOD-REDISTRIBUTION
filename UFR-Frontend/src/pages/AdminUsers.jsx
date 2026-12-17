import { useEffect, useState } from "react";
import AppLayout from "../components/AppLayout";
import api from "../services/api";

export default function AdminUsers() {
  const [users, setUsers] = useState([]);
  const [search, setSearch] = useState("");
  const [status, setStatus] = useState("");
  async function load() {
    const response = await api.get("/accounts/admin/users/", { params: { search, status } });
    setUsers(response.data);
  }
  useEffect(() => { load().catch(console.error); }, [search, status]);
  async function updateStatus(id, nextStatus) {
    await api.patch(`/accounts/admin/users/${id}/status/`, { status: nextStatus });
    load();
  }
  return (
    <AppLayout>
      <h2>User management</h2>
      <div className="row g-2 my-3">
        <div className="col-md-8"><input className="form-control" placeholder="Search name, email or phone" value={search} onChange={e=>setSearch(e.target.value)} /></div>
        <div className="col-md-4"><select className="form-select" value={status} onChange={e=>setStatus(e.target.value)}><option value="">All statuses</option>{["PENDING","ACTIVE","REJECTED","SUSPENDED"].map(s=><option key={s}>{s}</option>)}</select></div>
      </div>
      <div className="table-responsive panel">
        <table className="table align-middle mb-0">
          <thead><tr><th>User</th><th>Email</th><th>Role</th><th>Status</th><th>Actions</th></tr></thead>
          <tbody>{users.map(u=><tr key={u.id}>
            <td>{u.first_name} {u.last_name} <small className="d-block text-secondary">@{u.username}</small></td>
            <td>{u.email}</td><td>{u.role}</td><td><span className="badge text-bg-secondary">{u.status}</span></td>
            <td className="d-flex gap-1 flex-wrap">
              {u.status !== "ACTIVE" && <button className="btn btn-sm btn-success" onClick={()=>updateStatus(u.id,"ACTIVE")}>Approve</button>}
              {u.status !== "REJECTED" && <button className="btn btn-sm btn-outline-danger" onClick={()=>updateStatus(u.id,"REJECTED")}>Reject</button>}
              {u.status !== "SUSPENDED" && <button className="btn btn-sm btn-outline-secondary" onClick={()=>updateStatus(u.id,"SUSPENDED")}>Suspend</button>}
            </td>
          </tr>)}</tbody>
        </table>
      </div>
    </AppLayout>
  );
}
