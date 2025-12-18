@echo off
echo ========================================
echo GitHub 仓库创建和部署脚本
echo ========================================
echo.

REM 设置变量
set REPO_NAME=ai-education-website
set GITHUB_USER=1958126580@qq.com

echo 步骤 1: 检查Git状态
git status
echo.

echo 步骤 2: 创建GitHub仓库（需要手动操作）
echo 请在浏览器中完成以下操作：
echo 1. 访问 https://github.com/new
echo 2. 仓库名称输入: %REPO_NAME%
echo 3. 描述输入: 巴彦淖尔市中小学人工智能通识课程 - 国际一流AI教育平台
echo 4. 选择 Public（公开）
echo 5. 不要勾选 "Initialize this repository with a README"
echo 6. 点击 "Create repository"
echo.
echo 完成后，GitHub会显示仓库URL，格式如：
echo https://github.com/你的用户名/%REPO_NAME%.git
echo.
pause

echo.
echo 步骤 3: 请输入您的GitHub用户名（不是邮箱）
set /p GITHUB_USERNAME="GitHub用户名: "

echo.
echo 步骤 4: 添加远程仓库
git remote add origin https://github.com/%GITHUB_USERNAME%/%REPO_NAME%.git
echo.

echo 步骤 5: 推送代码到GitHub
echo 注意：系统会提示输入密码，请使用Personal Access Token
echo 如何获取Token：
echo 1. 访问 https://github.com/settings/tokens
echo 2. 点击 "Generate new token" - "Generate new token (classic)"
echo 3. 勾选 "repo" 权限
echo 4. 生成后复制token（只显示一次）
echo 5. 在密码提示时粘贴token
echo.
git push -u origin master
echo.

echo 步骤 6: 启用GitHub Pages
echo 请在浏览器中完成以下操作：
echo 1. 访问 https://github.com/%GITHUB_USERNAME%/%REPO_NAME%/settings/pages
echo 2. Source 选择 "Deploy from a branch"
echo 3. Branch 选择 "master" 和 "/ (root)"
echo 4. 点击 "Save"
echo 5. 等待几分钟后，网站将在以下地址可访问：
echo    https://%GITHUB_USERNAME%.github.io/%REPO_NAME%/
echo.

echo ========================================
echo 部署完成！
echo ========================================
echo.
echo 您的网站地址：
echo https://%GITHUB_USERNAME%.github.io/%REPO_NAME%/
echo.
echo 仓库地址：
echo https://github.com/%GITHUB_USERNAME%/%REPO_NAME%
echo.
pause
