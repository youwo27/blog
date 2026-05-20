<template>
  <div class="user-detail-container">
    <div v-if="loading" class="loading">加载中...</div>
    
    <div v-else-if="user" class="user-card">
      <div class="user-header">
        <img :src="user.avatar || defaultAvatar" alt="头像" class="user-avatar" />
        <h2>{{ user.username }}</h2>
        <div v-if="user.is_vip" class="vip-badge">VIP</div>
      </div>
      
      <div class="user-stats">
        <div class="stat">
          <span class="stat-value">{{ user.post_count }}</span>
          <span class="stat-label">帖子</span>
        </div>
        <div class="stat">
          <span class="stat-value">{{ user.follower_count }}</span>
          <span class="stat-label">粉丝</span>
        </div>
        <div class="stat">
          <span class="stat-value">{{ user.following_count }}</span>
          <span class="stat-label">关注</span>
        </div>
      </div>
      
      <div class="user-info">
        <div v-if="user.signature" class="info-item">
          <strong>个性签名：</strong>
          <p>{{ user.signature }}</p>
        </div>
        
        <div v-if="user.bio" class="info-item">
          <strong>个人简介：</strong>
          <p>{{ user.bio }}</p>
        </div>
        
        <div class="info-grid">
          <div v-if="user.location" class="info-item">
            <strong>位置：</strong>
            <span>{{ user.location }}</span>
          </div>
          
          <div v-if="user.website" class="info-item">
            <strong>网站：</strong>
            <a :href="user.website" target="_blank">{{ user.website }}</a>
          </div>
        </div>
      </div>
    </div>
    
    <div v-else class="error">
      用户不存在
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import { userApi } from '@/api/user'

const route = useRoute()
const user = ref(null)
const loading = ref(true)
const defaultAvatar = 'https://via.placeholder.com/150'

onMounted(async () => {
  try {
    const response = await userApi.getUser(route.params.id)
    user.value = response.data
  } catch (error) {
    console.error('Failed to fetch user:', error)
  } finally {
    loading.value = false
  }
})
</script>

<style scoped>
.user-detail-container {
  max-width: 600px;
  margin: 0 auto;
  padding: 20px;
}

.loading {
  text-align: center;
  padding: 40px;
  color: #666;
}

.error {
  text-align: center;
  padding: 40px;
  color: #c33;
}

.user-card {
  background: white;
  border-radius: 16px;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
  overflow: hidden;
}

.user-header {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  padding: 40px;
  text-align: center;
}

.user-avatar {
  width: 100px;
  height: 100px;
  border-radius: 50%;
  border: 4px solid white;
  margin-bottom: 16px;
}

.user-header h2 {
  font-size: 24px;
  margin-bottom: 8px;
}

.vip-badge {
  display: inline-block;
  background: #ffd700;
  color: #333;
  padding: 4px 12px;
  border-radius: 12px;
  font-size: 12px;
  font-weight: 700;
}

.user-stats {
  display: flex;
  justify-content: space-around;
  padding: 24px;
  border-bottom: 1px solid #f0f0f0;
}

.stat {
  text-align: center;
}

.stat-value {
  display: block;
  font-size: 24px;
  font-weight: 700;
  color: #333;
}

.stat-label {
  font-size: 12px;
  color: #666;
}

.user-info {
  padding: 24px;
}

.info-item {
  margin-bottom: 16px;
}

.info-item strong {
  display: block;
  color: #666;
  font-size: 12px;
  text-transform: uppercase;
  margin-bottom: 4px;
}

.info-item p,
.info-item span {
  color: #333;
  font-size: 14px;
  line-height: 1.6;
}

.info-item a {
  color: #667eea;
  text-decoration: none;
}

.info-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 16px;
  margin-top: 16px;
}
</style>
