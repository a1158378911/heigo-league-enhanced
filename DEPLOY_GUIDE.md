# HEIGO 联赛增强版 - 部署指南

## 🚀 一键部署到 Railway

### 步骤 1：准备 GitHub 仓库

1. 在 GitHub 创建新仓库（例如 `heigo-league-enhanced`）
2. 将本项目所有文件推送到仓库：

```bash
cd /home/admin/openclaw/workspace/heigo-league-enhanced

# 初始化 Git（如果还没有）
git init
git add .
git commit -m "HEIGO 联赛增强版 - 初始化"

# 关联远程仓库（替换为你的仓库地址）
git remote add origin https://github.com/你的用户名/heigo-league-enhanced.git
git branch -M main
git push -u origin main
```

### 步骤 2：部署到 Railway

1. 访问 https://railway.app/
2. 登录 GitHub 账号
3. 点击 **"New Project"**
4. 选择 **"Deploy from GitHub repo"**
5. 选择 `heigo-league-enhanced` 仓库
6. Railway 会自动识别并部署

### 步骤 3：配置环境变量（可选）

在 Railway 面板中添加：

```
SECRET_KEY=your-super-secret-key-change-this
```

> Railway 会自动提供 PostgreSQL 数据库（DATABASE_URL）

### 步骤 4：访问网站

部署完成后，Railway 会提供一个域名：
```
https://heigo-league-enhanced-production.up.railway.app
```

## 🎨 部署到 Render

### 步骤 1：创建 Web Service

1. 访问 https://render.com/
2. 登录 → **"New +"** → **"Web Service"**
3. 连接 GitHub 并选择仓库
4. 配置会自动识别

### 步骤 2：配置

- **Build Command:** `pip install -r requirements.txt`
- **Start Command:** `gunicorn run:app`

### 步骤 3：部署

点击 **"Create Web Service"**，等待部署完成。

## 💻 本地运行测试

```bash
cd heigo-league-enhanced

# 安装依赖
pip install -r requirements.txt

# 运行
python run.py
```

访问 http://localhost:5000/admin

**默认管理员：**
- 用户名：`magic_chicken`
- 密码：`zxcvbnm123`

## 📊 初始化数据库

如果是首次部署，数据库会自动创建。

如需手动初始化：

```bash
python -c "
from app import create_app, db
from app.models import Admin
from werkzeug.security import generate_password_hash

app = create_app()
with app.app_context():
    db.create_all()
    if not Admin.query.filter_by(username='magic_chicken').first():
        admin = Admin(
            username='magic_chicken',
            password_hash=generate_password_hash('zxcvbnm123')
        )
        db.session.add(admin)
        db.session.commit()
        print('默认管理员账号已创建')
"
```

## 🔒 安全建议

1. **修改默认密码** - 首次登录后立即修改
2. **设置 SECRET_KEY** - 使用强随机字符串
3. **启用 HTTPS** - Railway/Render 默认提供
4. **定期备份** - 使用导出功能备份数据

## 📝 常见问题

### Q: 部署后无法访问？
A: 检查 Railway/Render 的日志，查看是否有启动错误。

### Q: 数据库连接失败？
A: 确保 DATABASE_URL 环境变量正确配置。

### Q: 如何备份数据？
A: 登录后访问管理面板 → 导出 CSV。

### Q: 如何迁移到新版本？
A: 推送代码到 GitHub，Railway/Render 会自动重新部署。

---

## 🆘 需要帮助？

查看项目仓库的 Issues 或联系开发者。
