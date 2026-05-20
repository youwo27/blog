# Social Blog Frontend

基于 Vue 3 + Vite 构建的现代化社交论坛前端应用

## 技术栈

- **Vue 3** - 渐进式 JavaScript 框架
- **Vite** - 下一代前端构建工具
- **Vue Router** - Vue.js 官方路由
- **Pinia** - Vue 状态管理库
- **Axios** - HTTP 客户端

## 项目结构

```
frontend/
├── src/
│   ├── api/          # API 接口
│   ├── assets/       # 静态资源
│   ├── components/   # 公共组件
│   ├── router/       # 路由配置
│   ├── stores/       # Pinia 状态管理
│   ├── utils/        # 工具函数
│   ├── views/        # 页面组件
│   ├── App.vue       # 根组件
│   └── main.js       # 入口文件
├── index.html
├── package.json
└── vite.config.js
```

## 快速开始

### 安装依赖

```bash
npm install
```

### 开发模式

```bash
npm run dev
```

访问 http://localhost:3000

### 构建生产版本

```bash
npm run build
```

### 预览生产版本

```bash
npm run preview
```

## 功能特性

- ✅ 用户注册与登录
- ✅ JWT Token 认证
- ✅ 用户个人资料管理
- ✅ 响应式设计
- ✅ 现代化 UI 界面

## API 接口

前端通过代理连接到后端 API：

- 开发环境：`http://localhost:8000/api/`
- 所有 API 请求自动添加 JWT Token
- 支持 Token 自动刷新

## 页面路由

- `/` - 首页
- `/login` - 登录页面
- `/register` - 注册页面
- `/profile` - 个人中心（需登录）
- `/user/:id` - 用户详情页面
