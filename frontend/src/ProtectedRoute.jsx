import { Navigate, Outlet, useLocation } from 'react-router-dom'
import { useAuth } from './auth'

export default function ProtectedRoute() {
  const { user, loading } = useAuth()
  const location = useLocation()
  if (loading) return <p className="container mt-5">Loading…</p>
  if (!user) return <Navigate to="/login" replace state={{ from: location }} />
  return <Outlet />
}
