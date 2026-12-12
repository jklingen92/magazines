import { Route, Routes } from 'react-router-dom'
import ProtectedRoute from './ProtectedRoute'
import AuthForm from './pages/AuthForm'
import Home from './pages/Home'
import Subscriptions from './pages/Subscriptions'

export default function App() {
  return (
    <Routes>
      <Route path="/login" element={<AuthForm mode="login" />} />
      <Route path="/register" element={<AuthForm mode="register" />} />
      <Route element={<ProtectedRoute />}>
        <Route path="/" element={<Home />} />
        <Route path="/subscriptions" element={<Subscriptions />} />
      </Route>
    </Routes>
  )
}
