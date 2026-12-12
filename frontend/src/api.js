// API client: sends the session cookie and echoes the CSRF cookie in X-CSRFToken.
function getCookie(name) {
  const match = document.cookie.split('; ').find((c) => c.startsWith(`${name}=`))
  return match ? decodeURIComponent(match.split('=')[1]) : null
}

export class ApiError extends Error {
  constructor(status, data) {
    super(data?.detail || 'Request failed')
    this.status = status
    this.data = data
  }
}

export async function api(path, { method = 'GET', body } = {}) {
  const headers = {}
  if (body !== undefined) headers['Content-Type'] = 'application/json'
  if (method !== 'GET') {
    // Cookie is absent on first visit; fetch one before the first unsafe request.
    if (!getCookie('csrftoken')) await fetch('/api/auth/csrf/', { credentials: 'same-origin' })
    headers['X-CSRFToken'] = getCookie('csrftoken') ?? ''
  }
  const res = await fetch(`/api${path}`, {
    method,
    headers,
    credentials: 'same-origin',
    body: body === undefined ? undefined : JSON.stringify(body),
  })
  const data = res.status === 204 ? null : await res.json().catch(() => null)
  if (!res.ok) throw new ApiError(res.status, data)
  return data
}
