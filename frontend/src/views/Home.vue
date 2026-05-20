<template>
  <div class="home">
    <div class="hero">
      <div class="hero-content">
        <h1>欢迎来到 Social Blog</h1>
        <p>一个现代化的社交论坛平台，分享你的想法，连接世界</p>
        <div class="hero-actions">
          <router-link v-if="!isAuthenticated" to="/register" class="btn-hero">
            立即加入
          </router-link>
          <router-link v-else to="/profile" class="btn-hero">
            个人中心
          </router-link>
        </div>
      </div>
    </div>
    
    <div class="features">
      <h2>平台特色</h2>
      <div class="feature-grid">
        <div class="feature-card">
          <div class="feature-icon">🚀</div>
          <h3>快速便捷</h3>
          <p>简洁的界面设计，流畅的用户体验</p>
        </div>
        
        <div class="feature-card">
          <div class="feature-icon">💬</div>
          <h3>实时交流</h3>
          <p>即时消息通知，不错过任何互动</p>
        </div>
        
        <div class="feature-card">
          <div class="feature-icon">👥</div>
          <h3>社交互动</h3>
          <p>关注、点赞、评论，建立社交网络</p>
        </div>
        
        <div class="feature-card">
          <div class="feature-icon">🎨</div>
          <h3>个性定制</h3>
          <p>丰富的个人资料设置，展现独特个性</p>
        </div>
      </div>
    </div>
    
    <div class="stats-section">
      <div class="stat-card">
        <div class="stat-number">1000+</div>
        <div class="stat-label">活跃用户</div>
      </div>
      <div class="stat-card">
        <div class="stat-number">5000+</div>
        <div class="stat-label">精彩帖子</div>
      </div>
      <div class="stat-card">
        <div class="stat-number">10000+</div>
        <div class="stat-label">互动评论</div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { computed, onMounted } from 'vue'
import { useUserStore } from '@/stores/user'

const userStore = useUserStore()
const isAuthenticated = computed(() => userStore.isAuthenticated)

onMounted(() => {
  userStore.initializeAuth()
})
</script>

<style scoped>
.home {
  min-height: calc(100vh - 104px);
}

.hero {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  padding: 80px 20px;
  text-align: center;
  border-radius: 16px;
  margin-bottom: 60px;
}

.hero-content {
  max-width: 600px;
  margin: 0 auto;
}

.hero h1 {
  font-size: 48px;
  font-weight: 800;
  margin-bottom: 16px;
}

.hero p {
  font-size: 18px;
  opacity: 0.9;
  margin-bottom: 32px;
}

.btn-hero {
  display: inline-block;
  background: white;
  color: #667eea;
  padding: 14px 32px;
  border-radius: 8px;
  font-size: 16px;
  font-weight: 600;
  text-decoration: none;
  transition: all 0.3s ease;
}

.btn-hero:hover {
  transform: translateY(-2px);
  box-shadow: 0 8px 24px rgba(0, 0, 0, 0.2);
}

.features {
  margin-bottom: 60px;
}

.features h2 {
  text-align: center;
  font-size: 32px;
  font-weight: 700;
  margin-bottom: 40px;
  color: #333;
}

.feature-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 24px;
}

.feature-card {
  background: white;
  padding: 32px;
  border-radius: 16px;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
  text-align: center;
  transition: all 0.3s ease;
}

.feature-card:hover {
  transform: translateY(-8px);
  box-shadow: 0 12px 40px rgba(0, 0, 0, 0.12);
}

.feature-icon {
  font-size: 48px;
  margin-bottom: 16px;
}

.feature-card h3 {
  font-size: 20px;
  font-weight: 700;
  margin-bottom: 12px;
  color: #333;
}

.feature-card p {
  color: #666;
  font-size: 14px;
  line-height: 1.6;
}

.stats-section {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 24px;
  margin-bottom: 40px;
}

.stat-card {
  background: white;
  padding: 32px;
  border-radius: 16px;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
  text-align: center;
}

.stat-number {
  font-size: 36px;
  font-weight: 800;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
  margin-bottom: 8px;
}

.stat-label {
  color: #666;
  font-size: 14px;
  font-weight: 500;
}

@media (max-width: 768px) {
  .hero h1 {
    font-size: 32px;
  }
  
  .hero p {
    font-size: 16px;
  }
}
</style>
