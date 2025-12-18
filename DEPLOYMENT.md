# GitHub 部署完整指南

## 📋 部署前准备

已完成：

- ✅ Git 仓库已初始化
- ✅ 所有文件已提交到本地仓库
- ✅ README.md 已创建
- ✅ .gitignore 已配置

## 🚀 部署步骤

### 方法一：使用部署脚本（推荐）

1. **运行部署脚本**

   ```bash
   .\deploy-to-github.bat
   ```

2. **按照脚本提示操作**
   - 在浏览器中创建 GitHub 仓库
   - 输入您的 GitHub 用户名
   - 使用 Personal Access Token 推送代码
   - 启用 GitHub Pages

### 方法二：手动部署

#### 步骤 1：创建 GitHub 仓库

1. 访问 https://github.com/new
2. 填写仓库信息：
   - **Repository name**: `ai-education-website`
   - **Description**: `巴彦淖尔市中小学人工智能通识课程 - 国际一流AI教育平台`
   - **Visibility**: Public（公开）
   - **不要勾选** "Initialize this repository with a README"
3. 点击 "Create repository"

#### 步骤 2：获取 Personal Access Token

由于 GitHub 已不再支持密码认证，您需要创建 Personal Access Token：

1. 访问 https://github.com/settings/tokens
2. 点击 "Generate new token" → "Generate new token (classic)"
3. 设置：
   - **Note**: `AI Education Website Deployment`
   - **Expiration**: 选择过期时间（建议 90 天）
   - **Select scopes**: 勾选 `repo`（完整仓库访问权限）
4. 点击 "Generate token"
5. **立即复制 token**（只显示一次，请保存好）

#### 步骤 3：推送代码到 GitHub

在项目目录运行以下命令：

```bash
# 添加远程仓库（替换YOUR_USERNAME为您的GitHub用户名）
git remote add origin https://github.com/YOUR_USERNAME/ai-education-website.git

# 推送代码
git push -u origin master
```

当提示输入密码时，**粘贴您的 Personal Access Token**（不是密码）

#### 步骤 4：启用 GitHub Pages

1. 访问仓库设置页面：

   ```
   https://github.com/YOUR_USERNAME/ai-education-website/settings/pages
   ```

2. 配置 GitHub Pages：

   - **Source**: Deploy from a branch
   - **Branch**: master
   - **Folder**: / (root)
   - 点击 "Save"

3. 等待部署完成（通常 1-3 分钟）

4. 访问您的网站：
   ```
   https://YOUR_USERNAME.github.io/ai-education-website/
   ```

## 🔧 常见问题

### Q1: 推送时提示"Support for password authentication was removed"

**解决方案**：使用 Personal Access Token 代替密码

### Q2: 如何更新网站内容？

```bash
# 修改文件后
git add .
git commit -m "更新描述"
git push
```

GitHub Pages 会自动重新部署（1-3 分钟）

### Q3: 网站 404 错误

**检查项**：

1. GitHub Pages 是否已启用
2. 分支是否选择正确（master）
3. 等待几分钟让部署完成

### Q4: 如何绑定自定义域名？

1. 在仓库根目录创建 `CNAME` 文件
2. 文件内容为您的域名（如 `ai-edu.example.com`）
3. 在域名 DNS 设置中添加 CNAME 记录指向 `YOUR_USERNAME.github.io`

## 📊 部署检查清单

部署完成后，请检查：

- [ ] 仓库已创建并包含所有文件
- [ ] GitHub Pages 已启用
- [ ] 网站可以访问
- [ ] 主页正常显示
- [ ] 学生版入口可用
- [ ] 教师版入口可用
- [ ] 所有年级课程可访问
- [ ] 主题切换功能正常
- [ ] 移动端显示正常

## 🎯 优化建议

### 性能优化

- 考虑使用 CDN 加速
- 压缩图片资源
- 启用浏览器缓存

### SEO 优化

- 已包含 meta 标签
- 添加 sitemap.xml
- 提交到 Google Search Console

### 安全性

- 定期更新依赖
- 使用 HTTPS（GitHub Pages 自动启用）
- 定期轮换 Access Token

## 📞 需要帮助？

如果遇到问题：

1. 查看 GitHub Pages 部署日志
2. 检查浏览器控制台错误
3. 验证所有文件路径正确

## 🎉 部署成功！

恭喜！您的 AI 教育网站已成功部署到 GitHub Pages。

**网站地址**：`https://YOUR_USERNAME.github.io/ai-education-website/`

分享给学生和老师，开始 AI 教育之旅吧！
