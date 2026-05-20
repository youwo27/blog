import api from '@/utils/api'

export const userApi = {
  login(data) {
    return api.post('/login/', data)
  },

  logout(data) {
    return api.post('/logout/', data)
  },

  getProfile() {
    return api.get('/profile/')
  },

  updateProfile(data) {
    return api.patch('/profile/', data)
  },

  getUser(id) {
    return api.get(`/users/${id}/`)
  },

  getCaptcha() {
    return api.get('/captcha/')
  },

  sendEmailCode(data) {
    return api.post('/send-email-code/', data)
  },

  emailRegister(data) {
    return api.post('/email-register/', data)
  }
}
