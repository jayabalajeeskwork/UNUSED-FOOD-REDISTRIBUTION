import { BrowserRouter, Routes, Route, Navigate } from "react-router-dom";
import { useAuth } from "./context/AuthContext";
import ProtectedRoute from "./routes/ProtectedRoute";
import Login from "./pages/Login";
import Register from "./pages/Register";
import Dashboard from "./pages/Dashboard";
import AdminUsers from "./pages/AdminUsers";
import Donations from "./pages/Donations";
import FoodItems from "./pages/FoodItems";
import Deliveries from "./pages/Deliveries";

function HomeRedirect() {
  const { user } = useAuth();
  return <Navigate to={user ? "/dashboard" : "/login"} replace />;
}
export default function App() {
  return <BrowserRouter><Routes>
    <Route path="/" element={<HomeRedirect />} />
    <Route path="/login" element={<Login />} />
    <Route path="/register/:role" element={<Register />} />
    <Route path="/dashboard" element={<ProtectedRoute><Dashboard /></ProtectedRoute>} />
    <Route path="/admin/users" element={<ProtectedRoute roles={["ADMIN"]}><AdminUsers /></ProtectedRoute>} />
    <Route path="/donations" element={<ProtectedRoute><Donations /></ProtectedRoute>} />
    <Route path="/restaurant/food-items" element={<ProtectedRoute roles={["RESTAURANT"]}><FoodItems /></ProtectedRoute>} />
    <Route path="/deliveries" element={<ProtectedRoute roles={["VOLUNTEER"]}><Deliveries /></ProtectedRoute>} />
    <Route path="*" element={<HomeRedirect />} />
  </Routes></BrowserRouter>;
}
