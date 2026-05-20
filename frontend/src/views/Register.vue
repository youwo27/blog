<template>
  <div class="auth-container">
    <div class="auth-card">
      <div class="auth-header">
        <h1>创建账号</h1>
        <p>加入 Social Blog 社区</p>
      </div>

      <form @submit.prevent="handleRegister" class="auth-form">
        <div class="form-group">
          <label for="username">用户名</label>
          <input
            type="text"
            id="username"
            v-model="form.username"
            placeholder="请输入用户名"
            required
          />
          <span v-if="errors.username" class="field-error">{{ errors.username[0] }}</span>
        </div>

        <div class="form-group">
          <label for="password">密码</label>
          <input
            type="password"
            id="password"
            v-model="form.password"
            placeholder="请输入密码"
            required
          />
          <span v-if="errors.password" class="field-error">{{ errors.password[0] }}</span>
        </div>

        <div class="form-group">
          <label for="password2">确认密码</label>
          <input
            type="password"
            id="password2"
            v-model="form.password2"
            placeholder="请再次输入密码"
            required
          />
          <span v-if="errors.password2" class="field-error">{{ errors.password2[0] }}</span>
        </div>

        <div class="form-group">
          <label for="email">邮箱</label>
          <input
            type="email"
            id="email"
            v-model="form.email"
            placeholder="请输入邮箱"
            required
          />
          <span v-if="errors.email" class="field-error">{{ errors.email[0] }}</span>
        </div>

        <div class="form-group">
          <label for="captcha">图形验证码</label>
          <div class="input-with-btn">
            <input
              type="text"
              id="captcha"
              v-model="form.captcha_code"
              placeholder="请输入图形验证码"
              maxlength="4"
              required
            />
            <img
              v-if="captchaImage"
              :src="captchaImage"
              alt="验证码"
              class="captcha-image"
              @click="refreshCaptcha"
              title="点击刷新"
            />
            <span v-else class="captcha-loading">加载中...</span>
          </div>
          <span v-if="captchaError" class="field-error">{{ captchaError }}</span>
        </div>

        <div class="form-group">
          <label for="code">邮箱验证码</label>
          <div class="input-with-btn">
            <input
              type="text"
              id="code"
              v-model="form.code"
              placeholder="请输入6位邮箱验证码"
              maxlength="6"
              required
            />
            <button
              type="button"
              class="btn-send-code"
              :disabled="countdown > 0 || sendingCode || !form.captcha_code"
              @click="handleSendCode"
            >
              {{ countdown > 0 ? `${countdown}s` : '发送验证码' }}
            </button>
          </div>
          <span v-if="emailErrors.code" class="field-error">{{ emailErrors.code[0] }}</span>
        </div>

        <div v-if="error" class="error-message">
          {{ error }}
        </div>

        <div v-if="successMessage" class="success-message">
          {{ successMessage }}
        </div>

        <button type="submit" class="btn-primary" :disabled="loading">
          {{ loading ? '注册中...' : '注册' }}
        </button>
      </form>

      <div class="auth-footer">
        <p>已有账号？<router-link to="/login">立即登录</router-link></p>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { useUserStore } from '@/stores/user'
import { userApi } from '@/api/user'

const router = useRouter()
const userStore = useUserStore()

const loading = ref(false)
const error = ref('')
const successMessage = ref('')
const sendingCode = ref(false)
const countdown = ref(0)
const captchaError = ref('')
const captchaImage = ref('')
const captchaId = ref(null)

const form = ref({
  username: '',
  email: '',
  password: '',
  password2: '',
  captcha_code: '',
  code: ''
})

const errors = ref({})
const emailErrors = ref({})

let countdownTimer = null

const refreshCaptcha = async () => {
  try {
    const response = await userApi.getCaptcha()
    captchaId.value = response.data.captcha_id
    captchaImage.value = response.data.image_url
    captchaError.value = ''
  } catch (err) {
    console.error('获取验证码失败:', err)
  }
}

const handleSendCode = async () => {
  if (!form.value.email) {
    error.value = '请输入邮箱地址'
    return
  }

  if (!form.value.captcha_code) {
    captchaError.value = '请先输入图形验证码'
    return
  }

  sendingCode.value = true
  error.value = ''
  successMessage.value = ''
  captchaError.value = ''

  try {
    const response = await userApi.sendEmailCode({
      email: form.value.email,
      captcha_code: form.value.captcha_code,
      captcha_id: captchaId.value
    })

    if (response.data.code) {
      successMessage.value = `验证码已生成（开发模式）：${response.data.code}`
    } else {
      successMessage.value = response.data.message || '验证码已发送'
    }

    countdown.value = 60
    countdownTimer = setInterval(() => {
      countdown.value--
      if (countdown.value <= 0) {
        clearInterval(countdownTimer)
      }
    }, 1000)

    await refreshCaptcha()
  } catch (err) {
    const errMsg = err.response?.data?.error || '发送验证码失败'
    if (errMsg.includes('图形验证')) {
      captchaError.value = errMsg
      await refreshCaptcha()
    } else {
      error.value = errMsg
    }
  } finally {
    sendingCode.value = false
  }
}

const handleRegister = async () => {
  loading.value = true
  errors.value = {}
  emailErrors.value = {}
  error.value = ''
  successMessage.value = ''

  const result = await userStore.emailRegister({
    ...form.value,
    captcha_id: captchaId.value
  })

  if (!result.success) {
    if (typeof result.error === 'object') {
      emailErrors.value = result.error
    } else {
      error.value = result.error
    }
  }

  if (result.success) {
    router.push('/')
  }

  loading.value = false
}

onMounted(() => {
  refreshCaptcha()
})
</script>

<style scoped>
.auth-container {
  display: flex;
  justify-content: center;
  align-items: center;
  min-height: calc(100vh - 200px);
  padding: 20px;
}

.auth-card {
  background: white;
  border-radius: 16px;
  box-shadow: 0 10px 40px rgba(0, 0, 0, 0.1);
  padding: 40px;
  width: 100%;
  max-width: 420px;
}

.auth-header {
  text-align: center;
  margin-bottom: 32px;
}

.auth-header h1 {
  font-size: 28px;
  font-weight: 700;
  color: #1a1a1a;
  margin-bottom: 8px;
}

.auth-header p {
  color: #666;
  font-size: 14px;
}

.auth-form {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.form-group {
  display: flex;
  flex-direction: column;
  gap: 6px;
}

.form-group label {
  font-size: 14px;
  font-weight: 500;
  color: #333;
}

.form-group input {
  padding: 12px 16px;
  border: 2px solid #e5e7eb;
  border-radius: 10px;
  font-size: 14px;
  transition: all 0.3s ease;
}

.form-group input:focus {
  outline: none;
  border-color: #667eea;
  box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
}

.input-with-btn {
  display: flex;
  gap: 8px;
}

.input-with-btn input {
  flex: 1;
}

.btn-send-code {
  padding: 12px 16px;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  border: none;
  border-radius: 10px;
  font-size: 13px;
  font-weight: 500;
  cursor: pointer;
  white-space: nowrap;
  transition: all 0.3s ease;
}

.btn-send-code:hover:not(:disabled) {
  transform: translateY(-1px);
  box-shadow: 0 4px 12px rgba(102, 126, 234, 0.4);
}

.btn-send-code:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

.captcha-image {
  width: 100px;
  height: 40px;
  border-radius: 8px;
  cursor: pointer;
  border: 1px solid #e5e7eb;
}

.captcha-loading {
  width: 100px;
  height: 40px;
  display: flex;
  align-items: center;
  justify-content: center;
  background: #f5f5f5;
  border-radius: 8px;
  font-size: 12px;
  color: #999;
}

.field-error {
  color: #ef4444;
  font-size: 12px;
}

.error-message {
  padding: 12px;
  background: #fef2f2;
  border: 1px solid #fecaca;
  border-radius: 8px;
  color: #ef4444;
  font-size: 14px;
  text-align: center;
}

.success-message {
  padding: 12px;
  background: #f0fdf4;
  border: 1px solid #bbf7d0;
  border-radius: 8px;
  color: #22c55e;
  font-size: 14px;
  text-align: center;
}

.btn-primary {
  padding: 14px;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  border: none;
  border-radius: 10px;
  font-size: 16px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
  margin-top: 8px;
}

.btn-primary:hover:not(:disabled) {
  transform: translateY(-2px);
  box-shadow: 0 8px 20px rgba(102, 126, 234, 0.4);
}

.btn-primary:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

.auth-footer {
  text-align: center;
  margin-top: 24px;
  padding-top: 24px;
  border-top: 1px solid #e5e7eb;
}

.auth-footer p {
  color: #666;
  font-size: 14px;
}

.auth-footer a {
  color: #667eea;
  text-decoration: none;
  font-weight: 500;
}

.auth-footer a:hover {
  text-decoration: underline;
}
</style>
