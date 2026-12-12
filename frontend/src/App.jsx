import { Route, Routes } from 'react-router-dom'
import ProtectedRoute from './ProtectedRoute'
import AuthForm from './pages/AuthForm'
import Home from './pages/Home'

export default function App() {
  return (
    <Routes>
      <Route path="/login" element={<AuthForm mode="login" />} />
      <Route path="/register" element={<AuthForm mode="register" />} />
      <Route element={<ProtectedRoute />}>
        <Route path="/" element={<Home />} />
      </Route>
    </Routes>
  )
}
