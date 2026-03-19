import { describe, it, expect, vi, beforeEach } from 'vitest'
import { authApi } from '@/api/auth'
import { apiClient } from '@/api/client'

vi.mock('@/api/client', () => ({
  apiClient: {
    post: vi.fn(),
    get: vi.fn(),
  },
}))

describe('authApi', () => {
  beforeEach(() => {
    vi.clearAllMocks()
  })

  describe('login', () => {
    it('posts credentials and returns tokens', async () => {
      vi.mocked(apiClient.post).mockResolvedValue({
        data: { access: 'access-token', refresh: 'refresh-token' },
      })

      const result = await authApi.login('user@lti.com', 'password123')

      expect(apiClient.post).toHaveBeenCalledWith('/auth/token/', {
        email: 'user@lti.com',
        password: 'password123',
      })
      expect(result).toEqual({ access: 'access-token', refresh: 'refresh-token' })
    })

    it('propagates errors from the API', async () => {
      vi.mocked(apiClient.post).mockRejectedValue(new Error('Unauthorized'))

      await expect(authApi.login('bad@lti.com', 'wrong')).rejects.toThrow('Unauthorized')
    })
  })

  describe('refresh', () => {
    it('posts refresh token and returns new access token', async () => {
      vi.mocked(apiClient.post).mockResolvedValue({ data: { access: 'new-access' } })

      const result = await authApi.refresh('old-refresh-token')

      expect(apiClient.post).toHaveBeenCalledWith('/auth/token/refresh/', {
        refresh: 'old-refresh-token',
      })
      expect(result).toEqual({ access: 'new-access' })
    })
  })

  describe('me', () => {
    it('fetches and returns the current user', async () => {
      const mockUser = { id: 1, email: 'user@lti.com', full_name: 'Test User', role: 'recruiter' }
      vi.mocked(apiClient.get).mockResolvedValue({ data: mockUser })

      const result = await authApi.me()

      expect(apiClient.get).toHaveBeenCalledWith('/auth/me/')
      expect(result).toEqual(mockUser)
    })
  })
})
