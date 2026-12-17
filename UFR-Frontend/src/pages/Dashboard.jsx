
import { useEffect, useState } from "react";
import { useAuth } from "../context/AuthContext";
import AppLayout from "../components/AppLayout";
import api from "../services/api";

export default function Dashboard() {
  const { user } = useAuth();

  const [summary, setSummary] = useState({
    donations: 0,
    assignments: 0,
    users: 0
  });

  useEffect(() => {
    if (!user) return;

    async function load() {
      try {
        const [donations, assignments] = await Promise.all([
          api.get("/donations/"),
          api.get("/deliveries/")
        ]);

        const donationData = donations.data.results || donations.data;
        const assignmentData = assignments.data.results || assignments.data;

        setSummary(s => ({
          ...s,
          donations: donationData.length,
          assignments: assignmentData.length
        }));

        if (user.role === "ADMIN") {
          const users = await api.get("/accounts/admin/users/");
          const userData = users.data.results || users.data;

          setSummary(s => ({
            ...s,
            users: userData.length
          }));
        }
      } catch (error) {
        console.error("Dashboard loading error:", error);
      }
    }

    load();
  }, [user]);

  // Prevent errors when user is not loaded
  if (!user) {
    return <p className="p-4">Loading dashboard...</p>;
  }

  const role = user.role || "USER";

  return (
    <AppLayout>
      <h2>Welcome, {user.first_name || user.username}</h2>

      <p className="text-secondary">
        Your {role.toLowerCase()} dashboard
      </p>

      <div className="row g-3 mt-2">
        {role === "ADMIN" && (
          <Stat title="Registered users" value={summary.users} />
        )}

        <Stat title="Donations visible" value={summary.donations} />

        <Stat title="Delivery assignments" value={summary.assignments} />
      </div>

      <div className="panel mt-4">
        <h5>Getting started</h5>
        <p className="mb-0">
          Use the navigation menu to manage your FoodShare activities.
          More module screens can be added as the project is extended.
        </p>
      </div>
    </AppLayout>
  );
}

function Stat({ title, value }) {
  return (
    <div className="col-12 col-md-4">
      <div className="stat-card">
        <p>{title}</p>
        <h3>{value}</h3>
      </div>
    </div>
  );
}
