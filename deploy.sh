#!/bin/bash

# HEIGO 联赛增强版 - 快速部署脚本

echo "🚀 HEIGO 联赛增强版 - 部署准备"
echo "================================"

# 检查 Git
if ! command -v git &> /dev/null; then
    echo "❌ 未检测到 Git，请先安装 Git"
    exit 1
fi

# 检查 Python
if ! command -v python3 &> /dev/null; then
    echo "❌ 未检测到 Python3，请先安装 Python3"
    exit 1
fi

echo "✅ 环境检查通过"

# 初始化 Git 仓库
if [ ! -d ".git" ]; then
    echo "📦 初始化 Git 仓库..."
    git init
    git add .
    git commit -m "HEIGO 联赛增强版 - 初始化"
    echo "✅ Git 仓库初始化完成"
else
    echo "ℹ️  Git 仓库已存在"
fi

# 询问远程仓库
echo ""
echo "📍 请设置 GitHub 远程仓库地址"
echo "格式：https://github.com/你的用户名/heigo-league-enhanced.git"
read -p "远程仓库地址：" REMOTE_URL

if [ -n "$REMOTE_URL" ]; then
    git remote add origin $REMOTE_URL 2>/dev/null || git remote set-url origin $REMOTE_URL
    git branch -M main
    echo "📤 推送到 GitHub..."
    git push -u origin main
    echo "✅ 代码已推送到 GitHub"
fi

# 提供部署指引
echo ""
echo "================================"
echo "✨ 下一步操作："
echo ""
echo "1️⃣ Railway 部署："
echo "   - 访问 https://railway.app/"
echo "   - New Project → Deploy from GitHub repo"
echo "   - 选择 'heigo-league-enhanced' 仓库"
echo ""
echo "2️⃣ Render 部署："
echo "   - 访问 https://render.com/"
echo "   - New + → Web Service"
echo "   - 连接 GitHub 并选择仓库"
echo ""
echo "3️⃣ 本地测试："
echo "   pip install -r requirements.txt"
echo "   python run.py"
echo "   访问 http://localhost:5000"
echo ""
echo "================================"
echo "🎉 部署准备完成！"
