# HEIGO 足球经理联机联赛 - 增强版

🚀 **智能化后台管理增强版本**

## ✨ 新增功能

### 📊 批量操作
- **批量修改级别** - 一次性修改多位教练的联赛级别
- **批量修改评级** - 快速调整教练评级
- **批量删除** - 清理过期数据
- **全选/单选** - 灵活选择操作对象

### 📥 数据导入导出
- **CSV 导入** - 从 Excel/CSV 批量导入教练数据
- **CSV 导出** - 一键导出所有数据备份
- **自动去重** - 根据游戏 ID 智能更新/创建
- **错误报告** - 详细显示导入错误信息
- **模板下载** - 提供标准 CSV 模板

### ⚡ 快捷操作
- **一键评级** - S/A/B/C 快速切换
- **实时反馈** - 操作结果即时通知
- **拖拽上传** - 现代化的文件上传体验

### 📱 用户体验
- **响应式设计** - 手机/平板/电脑完美适配
- **通知系统** - 成功/错误/信息提示
- **进度显示** - 导入过程可视化

## 🚀 快速部署

### 方案一：Railway（推荐）

1. 访问 https://railway.app/
2. 登录 → New Project → Deploy from GitHub repo
3. 选择 `heigo-league-enhanced` 仓库
4. 自动部署完成

**环境变量（可选）：**
```
SECRET_KEY=your-secret-key-here
DATABASE_URL=postgresql://...  # Railway 自动提供
```

### 方案二：Render

1. 访问 https://render.com/
2. 登录 → New + → Web Service
3. 连接 GitHub 并选择仓库
4. 自动识别配置

### 方案三：本地运行

```bash
# 进入项目目录
cd heigo-league-enhanced

# 安装依赖
pip install -r requirements.txt

# 初始化数据库并运行
python run.py
```

访问 http://localhost:5000

## 🔐 默认管理员

- **用户名：** `magic_chicken`
- **密码：** `zxcvbnm123`

⚠️ **首次部署后请立即修改密码！**

## 📁 项目结构

```
heigo-league-enhanced/
├── app/
│   ├── __init__.py          # Flask 应用初始化
│   ├── models.py            # 数据模型
│   ├── routes.py            # 页面路由
│   ├── api.py               # API 接口（新增）
│   └── templates/
│       ├── admin/
│       │   ├── dashboard.html    # 增强版管理面板
│       │   ├── import_data.html  # 数据导入页面（新增）
│       │   ├── login.html
│       │   └── coach_form.html
│       └── ...
├── static/
│   └── uploads/avatars/     # 头像存储
├── requirements.txt
├── run.py
└── README.md
```

## 📋 CSV 导入格式

| 字段 | 必填 | 说明 |
|------|------|------|
| 游戏 ID | ✅ | 教练在游戏中的 ID（唯一标识） |
| 俱乐部 | ✅ | 当前执教的俱乐部名称 |
| 联赛级别 | ✅ | 超级/甲级/乙级 |
| 加入时间 | ❌ | YYYY-MM 或 YYYY-MM-DD |
| 论坛 ID | ❌ | 论坛用户名 |
| 职业生涯 | ❌ | 文字描述 |
| 评级 | ❌ | S/A/B/C（默认 C） |
| 星级 | ❌ | 1-5（默认 1） |
| 荣誉 | ❌ | 多个冠军用逗号分隔 |
| 座右铭 | ❌ | 个人签名 |

## 🆚 与原版对比

| 功能 | 原版 | 增强版 |
|------|------|--------|
| 单个编辑 | ✅ | ✅ |
| 批量修改级别 | ❌ | ✅ |
| 批量修改评级 | ❌ | ✅ |
| 批量删除 | ❌ | ✅ |
| CSV 导入 | ❌ | ✅ |
| CSV 导出 | ❌ | ✅ |
| 快捷评级 | ❌ | ✅ |
| 拖拽上传 | ❌ | ✅ |
| 实时通知 | ❌ | ✅ |

## 🛠️ 技术栈

- **后端：** Flask + SQLAlchemy + Flask-Login
- **前端：** 原生 JavaScript + CSS3
- **数据库：** SQLite（开发）/ PostgreSQL（生产）
- **部署：** Railway / Render

## 📝 更新日志

### v2.0 - 2026-04-10
- ✨ 新增批量操作功能
- ✨ 新增 CSV 导入导出
- ✨ 新增快捷评级
- ✨ 新增实时通知系统
- 🎨 优化管理面板 UI
- 🐛 修复已知问题

---

## 🙏 致谢

基于 HEIGO 足球经理联机联赛 原版开发

**原项目地址：** https://github.com/laubob03/pgm-league
