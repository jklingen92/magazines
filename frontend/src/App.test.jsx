import { render, screen } from '@testing-library/react'
import { MemoryRouter } from 'react-router-dom'
import { afterEach, expect, test, vi } from 'vitest'
import App from './App'
import { AuthProvider } from './auth'

afterEach(() => vi.unstubAllGlobals())

function renderAt(path) {
  return render(
    <MemoryRouter initialEntries={[path]}>
      <AuthProvider><App /></AuthProvider>
    </MemoryRouter>,
  )
}

test('unauthenticated users are redirected to login from protected routes', async () => {
  vi.stubGlobal('fetch', vi.fn(async () => new Response('{}', { status: 403 })))
  renderAt('/')
  expect(await screen.findByRole('heading', { name: 'Log in' })).toBeInTheDocument()
})

test('authenticated users see the protected page', async () => {
  vi.stubGlobal('fetch', vi.fn(async () =>
    new Response(JSON.stringify({ id: 1, email: 'a@example.com' }), { status: 200 })))
  renderAt('/')
  expect(await screen.findByText(/a@example.com/)).toBeInTheDocument()
})

test('My subscriptions page lists the user\'s subscriptions', async () => {
  const subs = [{
    id: 1, status: 'active', end_date: '2027-01-14',
    magazine: { id: 1, title: 'The Weekly Gadget' },
    address: { name: 'Demo User', line1: '1 Main St', line2: '', city: 'Springfield', region: 'IL', postal_code: '62701', country: 'US' },
  }]
  vi.stubGlobal('fetch', vi.fn(async (url) => new Response(
    JSON.stringify(String(url).includes('/subscriptions/') ? subs : { id: 1, email: 'a@example.com' }), { status: 200 })))
  renderAt('/subscriptions')
  expect(await screen.findByText('The Weekly Gadget')).toBeInTheDocument()
  expect(screen.getByText('active')).toBeInTheDocument()
  expect(screen.getByText('2027-01-14')).toBeInTheDocument()
  expect(screen.getByText(/1 Main St/)).toBeInTheDocument()
})
