import { defineStore } from 'pinia'
import { userApi } from '@/api/user'

export const useUserStore = defineStore('user', {
  state: () => ({
    user: null,
    isAuthenticated: false,
    loading: false,
    error: null
  }),
  
  getters: {
    getUser: (state) => state.user,
    isLoggedIn: (state) => state.isAuthenticated
  },
  
  actions: {
    async login(credentials) {
      this.loading = true
      this.error = null
      
      try {
        const response = await userApi.login(credentials)
        const { user, access, refresh } = response.data
        
        localStorage.setItem('access_token', access)
        localStorage.setItem('refresh_token', refresh)
        
        this.user = user
        this.isAuthenticated = true
        
        return { success: true }
      } catch (error) {
        this.error = error.response?.data?.error || '登录失败'
        return { success: false, error: this.error }
      } finally {
        this.loading = false
      }
    },
    
    async register(userData) {
      this.loading = true
      this.error = null
      
      try {
        const response = await userApi.register(userData)
        const { user, access, refresh } = response.data
        
        localStorage.setItem('access_token', access)
        localStorage.setItem('refresh_token', refresh)
        
        this.user = user
        this.isAuthenticated = true
        
        return { success: true }
      } catch (error) {
        this.error = error.response?.data || { error: '注册失败' }
        return { success: false, error: this.error }
      } finally {
        this.loading = false
      }
    },
    
    async logout() {
      try {
        const refreshToken = localStorage.getItem('refresh_token')
        if (refreshToken) {
          await userApi.logout({ refresh: refreshToken })
        }
      } catch (error) {
        console.error('Logout error:', error)
      } finally {
        localStorage.removeItem('access_token')
        localStorage.removeItem('refresh_token')
        this.user = null
        this.isAuthenticated = false
      }
    },
    
    async fetchProfile() {
      if (!this.isAuthenticated) return
      
      this.loading = true
      
      try {
        const response = await userApi.getProfile()
        this.user = response.data
      } catch (error) {
        console.error('Fetch profile error:', error)
        this.logout()
      } finally {
        this.loading = false
      }
    },
    
    async updateProfile(data) {
      this.loading = true
      this.error = null

      try {
        const response = await userApi.updateProfile(data)
        this.user = response.data
        return { success: true }
      } catch (error) {
        this.error = error.response?.data || { error: '更新失败' }
        return { success: false, error: this.error }
      } finally {
        this.loading = false
      }
    },

    async emailRegister(userData) {
      this.loading = true
      this.error = null

      try {
        const response = await userApi.emailRegister(userData)
        const { user, access, refresh } = response.data

        localStorage.setItem('access_token', access)
        localStorage.setItem('refresh_token', refresh)

        this.user = user
        this.isAuthenticated = true

        return { success: true }
      } catch (error) {
        this.error = error.response?.data || { error: '注册失败' }
        return { success: false, error: this.error }
      } finally {
        this.loading = false
      }
    },

    initializeAuth() {
      const token = localStorage.getItem('access_token')
      if (token) {
        this.isAuthenticated = true
        this.fetchProfile()
      }
    }
  }
})
