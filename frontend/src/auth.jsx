import { createContext, useContext, useEffect, useState } from 'react'
import { api, ApiError } from './api'

const AuthContext = createContext(null)

export function AuthProvider({ children }) {
  const [user, setUser] = useState(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    api('/auth/me/')
      .then(setUser)
      .catch((err) => {
        // 401/403 just means "not logged in"; anything else is a real problem.
        if (!(err instanceof ApiError) || ![401, 403].includes(err.status)) console.error(err)
        setUser(null)
      })
      .finally(() => setLoading(false))
  }, [])

  const value = {
    user,
    loading,
    login: async (email, password) => setUser(await api('/auth/login/', { method: 'POST', body: { email, password } })),
    register: async (email, password) =>
      setUser(await api('/auth/register/', { method: 'POST', body: { email, password } })),
    logout: async () => {
      await api('/auth/logout/', { method: 'POST' })
      setUser(null)
    },
  }
  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>
}

export const useAuth = () => useContext(AuthContext)
