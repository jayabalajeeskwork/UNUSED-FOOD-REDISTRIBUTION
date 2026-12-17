import { useEffect, useState } from "react";
import AppLayout from "../components/AppLayout";
import api from "../services/api";

export default function Deliveries() {
  const [rows, setRows] = useState([]);
  async function load(){const r=await api.get("/deliveries/");setRows(r.data);}
  useEffect(()=>{load().catch(console.error)},[]);
  async function update(id,status){await api.patch(`/deliveries/${id}/status/`,{status});load();}
  return <AppLayout><h2>My deliveries</h2><div className="panel table-responsive"><table className="table">
    <thead><tr><th>Donation</th><th>Status</th><th>Actions</th></tr></thead>
    <tbody>{rows.map(r=><tr key={r.id}><td>{r.donation_title}</td><td>{r.status}</td><td className="d-flex gap-1 flex-wrap">
      {r.status==="ACCEPTED" && <><button className="btn btn-sm btn-outline-danger" onClick={()=>update(r.id,"REJECTED")}>Reject</button><button className="btn btn-sm btn-success" onClick={()=>update(r.id,"PICKED_UP")}>Picked up</button></>}
      {r.status==="PICKED_UP" && <button className="btn btn-sm btn-success" onClick={()=>update(r.id,"DELIVERED")}>Delivered</button>}
    </td></tr>)}</tbody></table></div></AppLayout>;
}
