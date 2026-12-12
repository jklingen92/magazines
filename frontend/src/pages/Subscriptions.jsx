import { useEffect, useState } from 'react'
import { Link } from 'react-router-dom'
import { api } from '../api'

function formatAddress(a) {
  return [a.name, a.line1, a.line2, `${a.city}${a.region ? `, ${a.region}` : ''} ${a.postal_code}`, a.country]
    .filter(Boolean).join(', ')
}

export default function Subscriptions() {
  const [subs, setSubs] = useState(null)
  const [error, setError] = useState(null)

  useEffect(() => {
    api('/subscriptions/').then(setSubs).catch((e) => {
      console.error('Failed to load subscriptions', e)
      setError('Could not load your subscriptions.')
    })
  }, [])

  return (
    <div className="container mt-5">
      <h1 className="h3">My subscriptions</h1>
      <p><Link to="/">Back</Link></p>
      {error && <div className="alert alert-danger">{error}</div>}
      {subs && subs.length === 0 && <p>You have no subscriptions yet.</p>}
      {subs && subs.length > 0 && (
        <table className="table">
          <thead>
            <tr><th>Magazine</th><th>Status</th><th>End date</th><th>Ship to</th></tr>
          </thead>
          <tbody>
            {subs.map((s) => (
              <tr key={s.id}>
                <td>{s.magazine.title}</td>
                <td>{s.status}</td>
                <td>{s.end_date ?? '—'}</td>
                <td>{formatAddress(s.address)}</td>
              </tr>
            ))}
          </tbody>
        </table>
      )}
    </div>
  )
}
