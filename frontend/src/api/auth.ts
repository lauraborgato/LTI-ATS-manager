import { apiClient } from './client'
import type { User } from '@/types'

export const authApi = {
  async login(email: string, password: string): Promise<{ access: string; refresh: string }> {
    const { data } = await apiClient.post('/auth/token/', { email, password })
    return data
  },

  async refresh(refreshToken: string): Promise<{ access: string }> {
    const { data } = await apiClient.post('/auth/token/refresh/', { refresh: refreshToken })
    return data
  },

  async me(): Promise<User> {
    const { data } = await apiClient.get('/auth/me/')
    return data
  },
}
