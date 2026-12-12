import { Link, useNavigate } from 'react-router-dom'
import { useAuth } from '../auth'

export default function Home() {
  const { user, logout } = useAuth()
  const navigate = useNavigate()
  return (
    <div className="container mt-5">
      <h1 className="h3">Magazines</h1>
      <p>Signed in as {user.email}</p>
      <p><Link to="/subscriptions">My subscriptions</Link></p>
      <button className="btn btn-outline-secondary"
        onClick={async () => { await logout(); navigate('/login') }}>Log out</button>
    </div>
  )
}
