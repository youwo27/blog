<template>
  <div class="profile-container">
    <div class="profile-card">
      <div class="profile-header">
        <div class="avatar-section">
          <img :src="user?.avatar || defaultAvatar" alt="头像" class="avatar" />
          <h2>{{ user?.username }}</h2>
          <p class="email">{{ user?.email }}</p>
          <div v-if="user?.is_vip" class="vip-badge">VIP</div>
        </div>
        
        <div class="stats">
          <div class="stat-item">
            <span class="stat-number">{{ user?.post_count || 0 }}</span>
            <span class="stat-label">帖子</span>
          </div>
          <div class="stat-item">
            <span class="stat-number">{{ user?.follower_count || 0 }}</span>
            <span class="stat-label">粉丝</span>
          </div>
          <div class="stat-item">
            <span class="stat-number">{{ user?.following_count || 0 }}</span>
            <span class="stat-label">关注</span>
          </div>
          <div class="stat-item">
            <span class="stat-number">{{ user?.credit || 0 }}</span>
            <span class="stat-label">积分</span>
          </div>
        </div>
      </div>
      
      <div class="profile-tabs">
        <button 
          :class="['tab', { active: activeTab === 'info' }]"
          @click="activeTab = 'info'"
        >
          个人信息
        </button>
        <button 
          :class="['tab', { active: activeTab === 'edit' }]"
          @click="activeTab = 'edit'"
        >
          编辑资料
        </button>
      </div>
      
      <div v-if="activeTab === 'info'" class="profile-info">
        <div class="info-item">
          <span class="info-label">个性签名</span>
          <p class="info-value">{{ user?.signature || '这个人很懒，什么都没写...' }}</p>
        </div>
        <div class="info-item">
          <span class="info-label">个人简介</span>
          <p class="info-value">{{ user?.bio || '暂无简介' }}</p>
        </div>
        <div class="info-row">
          <div class="info-item">
            <span class="info-label">性别</span>
            <p class="info-value">{{ genderText }}</p>
          </div>
          <div class="info-item">
            <span class="info-label">生日</span>
            <p class="info-value">{{ user?.birthday || '未设置' }}</p>
          </div>
        </div>
        <div class="info-row">
          <div class="info-item">
            <span class="info-label">位置</span>
            <p class="info-value">{{ user?.location || '未设置' }}</p>
          </div>
          <div class="info-item">
            <span class="info-label">网站</span>
            <p class="info-value">
              <a v-if="user?.website" :href="user.website" target="_blank">{{ user.website }}</a>
              <span v-else>未设置</span>
            </p>
          </div>
        </div>
      </div>
      
      <div v-if="activeTab === 'edit'" class="profile-edit">
        <form @submit.prevent="handleUpdate" class="edit-form">
          <div class="form-row">
            <div class="form-group">
              <label for="signature">个性签名</label>
              <input
                type="text"
                id="signature"
                v-model="editForm.signature"
                placeholder="写点什么吧..."
                maxlength="200"
              />
            </div>
            
            <div class="form-group">
              <label for="gender">性别</label>
              <select id="gender" v-model="editForm.gender">
                <option value="male">男</option>
                <option value="female">女</option>
                <option value="other">保密</option>
              </select>
            </div>
          </div>
          
          <div class="form-group">
            <label for="bio">个人简介</label>
            <textarea
              id="bio"
              v-model="editForm.bio"
              placeholder="介绍一下自己..."
              rows="4"
              maxlength="500"
            ></textarea>
          </div>
          
          <div class="form-row">
            <div class="form-group">
              <label for="birthday">生日</label>
              <input
                type="date"
                id="birthday"
                v-model="editForm.birthday"
              />
            </div>
            
            <div class="form-group">
              <label for="location">位置</label>
              <input
                type="text"
                id="location"
                v-model="editForm.location"
                placeholder="你在哪里？"
              />
            </div>
          </div>
          
          <div class="form-group">
            <label for="website">网站</label>
            <input
              type="url"
              id="website"
              v-model="editForm.website"
              placeholder="https://example.com"
            />
          </div>
          
          <div v-if="error" class="error-message">{{ error }}</div>
          <div v-if="success" class="success-message">{{ success }}</div>
          
          <button type="submit" class="btn-primary" :disabled="loading">
            {{ loading ? '保存中...' : '保存修改' }}
          </button>
        </form>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useUserStore } from '@/stores/user'

const userStore = useUserStore()
const user = computed(() => userStore.user)

const activeTab = ref('info')
const loading = ref(false)
const error = ref('')
const success = ref('')

const defaultAvatar = 'https://via.placeholder.com/150'

const editForm = ref({
  signature: '',
  bio: '',
  gender: 'other',
  birthday: '',
  location: '',
  website: ''
})

const genderText = computed(() => {
  const genders = { male: '男', female: '女', other: '保密' }
  return genders[user.value?.gender] || '保密'
})

onMounted(() => {
  if (user.value) {
    editForm.value = {
      signature: user.value.signature || '',
      bio: user.value.bio || '',
      gender: user.value.gender || 'other',
      birthday: user.value.birthday || '',
      location: user.value.location || '',
      website: user.value.website || ''
    }
  }
})

const handleUpdate = async () => {
  loading.value = true
  error.value = ''
  success.value = ''
  
  const result = await userStore.updateProfile(editForm.value)
  
  if (result.success) {
    success.value = '更新成功！'
    setTimeout(() => {
      success.value = ''
    }, 3000)
  } else {
    error.value = '更新失败，请重试'
  }
  
  loading.value = false
}
</script>

<style scoped>
.profile-container {
  max-width: 800px;
  margin: 0 auto;
  padding: 20px;
}

.profile-card {
  background: white;
  border-radius: 16px;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
  overflow: hidden;
}

.profile-header {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  padding: 40px;
  text-align: center;
}

.avatar-section {
  margin-bottom: 24px;
}

.avatar {
  width: 120px;
  height: 120px;
  border-radius: 50%;
  border: 4px solid white;
  margin-bottom: 16px;
}

.avatar-section h2 {
  font-size: 24px;
  margin-bottom: 8px;
}

.email {
  opacity: 0.9;
  font-size: 14px;
}

.vip-badge {
  display: inline-block;
  background: #ffd700;
  color: #333;
  padding: 4px 12px;
  border-radius: 12px;
  font-size: 12px;
  font-weight: 700;
  margin-top: 8px;
}

.stats {
  display: flex;
  justify-content: center;
  gap: 40px;
}

.stat-item {
  display: flex;
  flex-direction: column;
  gap: 4px;
}

.stat-number {
  font-size: 24px;
  font-weight: 700;
}

.stat-label {
  font-size: 12px;
  opacity: 0.9;
}

.profile-tabs {
  display: flex;
  border-bottom: 2px solid #f0f0f0;
}

.tab {
  flex: 1;
  padding: 16px;
  border: none;
  background: none;
  font-size: 16px;
  font-weight: 600;
  color: #666;
  cursor: pointer;
  transition: all 0.3s ease;
}

.tab.active {
  color: #667eea;
  border-bottom: 2px solid #667eea;
  margin-bottom: -2px;
}

.profile-info {
  padding: 32px;
}

.info-item {
  margin-bottom: 24px;
}

.info-label {
  display: block;
  font-size: 12px;
  font-weight: 600;
  color: #999;
  text-transform: uppercase;
  margin-bottom: 8px;
}

.info-value {
  font-size: 16px;
  color: #333;
}

.info-value a {
  color: #667eea;
  text-decoration: none;
}

.info-row {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 24px;
  margin-bottom: 24px;
}

.profile-edit {
  padding: 32px;
}

.edit-form {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.form-row {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 20px;
}

.form-group {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.form-group label {
  font-size: 14px;
  font-weight: 600;
  color: #333;
}

.form-group input,
.form-group select,
.form-group textarea {
  padding: 12px;
  border: 2px solid #e0e0e0;
  border-radius: 8px;
  font-size: 14px;
  transition: all 0.3s ease;
}

.form-group input:focus,
.form-group select:focus,
.form-group textarea:focus {
  outline: none;
  border-color: #667eea;
}

.error-message {
  background: #fee;
  color: #c33;
  padding: 12px;
  border-radius: 8px;
  text-align: center;
}

.success-message {
  background: #efe;
  color: #3c3;
  padding: 12px;
  border-radius: 8px;
  text-align: center;
}

.btn-primary {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  border: none;
  padding: 14px;
  border-radius: 8px;
  font-size: 16px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
}

.btn-primary:hover:not(:disabled) {
  transform: translateY(-2px);
  box-shadow: 0 6px 20px rgba(102, 126, 234, 0.4);
}

.btn-primary:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

@media (max-width: 768px) {
  .stats {
    gap: 20px;
  }
  
  .info-row,
  .form-row {
    grid-template-columns: 1fr;
  }
}
</style>
