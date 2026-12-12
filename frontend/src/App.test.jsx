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
