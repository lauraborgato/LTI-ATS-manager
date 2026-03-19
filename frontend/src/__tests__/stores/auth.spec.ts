import { describe, it, expect, beforeEach, vi } from 'vitest'
import { setActivePinia, createPinia } from 'pinia'
import { useAuthStore } from '@/stores/auth'
import { authApi } from '@/api/auth'

vi.mock('@/api/auth', () => ({
  authApi: {
    login: vi.fn(),
    me: vi.fn(),
  },
}))

describe('useAuthStore', () => {
  beforeEach(() => {
    setActivePinia(createPinia())
    localStorage.clear()
    vi.clearAllMocks()
  })

  it('initialises as unauthenticated when no token in localStorage', () => {
    const store = useAuthStore()
    expect(store.isAuthenticated).toBe(false)
    expect(store.user).toBeNull()
  })

  it('isAuthenticated is true when access_token exists in localStorage', () => {
    localStorage.setItem('access_token', 'existing-token')
    const store = useAuthStore()
    expect(store.isAuthenticated).toBe(true)
  })

  it('login stores tokens and fetches current user', async () => {
    vi.mocked(authApi.login).mockResolvedValue({ access: 'acc-tok', refresh: 'ref-tok' })
    vi.mocked(authApi.me).mockResolvedValue({
      id: 1,
      email: 'recruiter@lti.com',
      full_name: 'Recruiter User',
      role: 'recruiter',
    })

    const store = useAuthStore()
    await store.login('recruiter@lti.com', 'testpass123')

    expect(store.isAuthenticated).toBe(true)
    expect(store.accessToken).toBe('acc-tok')
    expect(localStorage.getItem('access_token')).toBe('acc-tok')
    expect(localStorage.getItem('refresh_token')).toBe('ref-tok')
    expect(store.user?.email).toBe('recruiter@lti.com')
    expect(store.userRole).toBe('recruiter')
  })

  it('logout clears user, token and localStorage', async () => {
    vi.mocked(authApi.login).mockResolvedValue({ access: 'acc-tok', refresh: 'ref-tok' })
    vi.mocked(authApi.me).mockResolvedValue({
      id: 1,
      email: 'recruiter@lti.com',
      full_name: 'Recruiter User',
      role: 'recruiter',
    })

    const store = useAuthStore()
    await store.login('recruiter@lti.com', 'testpass123')
    store.logout()

    expect(store.isAuthenticated).toBe(false)
    expect(store.user).toBeNull()
    expect(store.accessToken).toBeNull()
    expect(localStorage.getItem('access_token')).toBeNull()
    expect(localStorage.getItem('refresh_token')).toBeNull()
  })

  it('userRole is null when not authenticated', () => {
    const store = useAuthStore()
    expect(store.userRole).toBeNull()
  })
})
