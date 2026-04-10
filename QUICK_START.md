# 🚀 快速开始

## 项目已准备完成！

你的 **HEIGO 联赛增强版** 已经搭建完成，位于：

```
/home/admin/openclaw/workspace/heigo-league-enhanced/
```

## ✨ 新增的智能功能

### 1. 批量操作
- ✅ 批量修改教练级别（超级/甲级/乙级）
- ✅ 批量修改评级（S/A/B/C）
- ✅ 批量删除教练
- ✅ 全选/单选灵活操作

### 2. 数据导入导出
- ✅ CSV 批量导入（支持 Excel 导出）
- ✅ 一键导出所有数据
- ✅ 自动去重（根据游戏 ID 更新/创建）
- ✅ 错误报告（详细显示失败原因）
- ✅ 模板下载（标准 CSV 格式）

### 3. 快捷操作
- ✅ 一键评级（S/A/B/C 快速切换）
- ✅ 实时通知（成功/错误提示）
- ✅ 拖拽上传（现代化 UI）

## 📋 立即使用

### 方案 A：本地测试（推荐先测试）

```bash
# 1. 进入项目目录
cd /home/admin/openclaw/workspace/heigo-league-enhanced

# 2. 安装依赖
pip install -r requirements.txt

# 3. 运行
python run.py

# 4. 访问后台
浏览器打开：http://localhost:5000/admin
用户名：magic_chicken
密码：zxcvbnm123
```

### 方案 B：部署到 Railway（永久在线）

```bash
# 1. 进入项目目录
cd /home/admin/openclaw/workspace/heigo-league-enhanced

# 2. 运行部署脚本
./deploy.sh

# 3. 按提示输入 GitHub 仓库地址
# 格式：https://github.com/你的用户名/heigo-league-enhanced.git

# 4. 推送完成后，访问 Railway 部署
# https://railway.app/
# → New Project → Deploy from GitHub repo
# → 选择你的仓库
```

### 方案 C：部署到 Render

```bash
# 1. 同上，先推送到 GitHub

# 2. 访问 Render 部署
# https://render.com/
# → New + → Web Service
# → 连接 GitHub 并选择仓库
# → 自动识别配置
```

## 📊 管理面板功能

登录后访问 `/admin/dashboard`：

| 功能 | 位置 | 说明 |
|------|------|------|
| 数据总览 | 首页 | 统计卡片 + 教练列表 |
| 批量操作 | 列表上方 | 选择后批量修改/删除 |
| 快捷评级 | 列表内 | 一键 S/A/B/C |
| 数据导入 | 侧边栏 | CSV 批量导入 |
| 数据导出 | 右上角 | 导出所有数据 |
| 添加教练 | 侧边栏 | 单个添加 |

## 📥 CSV 导入示例

下载模板后，用 Excel 编辑：

| 游戏 ID | 俱乐部 | 联赛级别 | 加入时间 | 论坛 ID | 评级 | 星级 | 荣誉 |
|---------|--------|----------|----------|---------|------|------|------|
| MagicChicken | 托特纳姆热刺 | 超级 | 2024-01 | 魔法鸡 | S | 5 | 超级联赛冠军 |
| CoachWang | 拜仁慕尼黑 | 甲级 | 2024-03 | 王教练 | A | 3 | 甲级联赛冠军 |

保存为 CSV（UTF-8 编码），然后上传即可。

## 🔒 安全提醒

⚠️ **首次部署后请立即修改默认密码！**

1. 登录后台
2. 修改管理员密码（需要自行添加此功能或手动修改数据库）

## 📁 项目文件

```
heigo-league-enhanced/
├── app/                      # Flask 应用
│   ├── api.py               # API 接口（批量操作/导入导出）
│   ├── routes.py            # 页面路由
│   ├── models.py            # 数据模型
│   └── templates/admin/     # 后台模板
├── README.md                # 详细说明
├── DEPLOY_GUIDE.md          # 部署指南
├── QUICK_START.md           # 本文件
├── deploy.sh                # 部署脚本
├── Procfile                 # Railway/Render 配置
├── railway.json             # Railway 配置
├── render.yaml              # Render 配置
└── requirements.txt         # Python 依赖
```

## 🆘 遇到问题？

1. **本地运行失败** → 检查 Python 版本（需要 3.8+）
2. **依赖安装失败** → `pip install --upgrade pip`
3. **部署问题** → 查看 DEPLOY_GUIDE.md
4. **功能需求** → 查看 README.md

---

**祝你使用愉快！** 🎉
