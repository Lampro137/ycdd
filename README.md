# 故事创作智能体

这是一个基于Flask和OpenAI API的故事创作智能体，可以根据用户选择的故事背景和角色身份生成相应的故事内容。

## 项目结构

- `story_agent.py`: 主程序文件，包含Flask应用和API调用逻辑
- `story_agent.html`: 前端界面（程序自动生成）
- `requirements.txt`: Python依赖包列表
- `.env`: 环境变量文件（需自行创建）

## 运行方式

### 1. 本地运行

1. 克隆仓库到本地
2. 安装依赖：
   ```
   pip install -r requirements.txt
   ```
3. 创建`.env`文件，添加以下内容：
   ```
   OPENAI_API_KEY=你的API密钥
   OPENAI_BASE_URL=https://api-inference.modelscope.cn/v1
   ```
4. 运行应用：
   ```
   python story_agent.py
   ```
5. 访问 http://localhost:5000

### 2. 使用GitHub Codespaces直接运行（无需本地环境）

1. 将项目上传到GitHub后，在仓库页面点击绿色的"Code"按钮
2. 选择"Codespaces"选项卡
3. 点击"+"创建新的Codespace
4. Codespace启动后，在终端中运行：
   ```
   pip install -r requirements.txt
   ```
5. 创建`.env`文件并添加API密钥
6. 运行应用：
   ```
   python story_agent.py
   ```
7. Codespace会自动检测端口并提供预览链接

## 将项目上传到GitHub

1. 创建一个新的GitHub仓库（不要初始化README或.gitignore）
2. 在本地项目目录中执行以下命令：
   ```
   git init
   git add .
   git commit -m "初始提交"
   git remote add origin https://github.com/你的用户名/你的仓库名.git
   git push -u origin main
   ```

## 部署到云端

### 选项1: GitHub Pages + Flask后端部署

**注意：** GitHub Pages只能托管静态网站，对于Flask后端API，需要结合其他服务。

### 选项2: Vercel部署（推荐，与GitHub集成最简单）

1. 注册/登录Vercel账号 (https://vercel.com)
2. 点击"New Project"按钮
3. 选择"Import from Git Repository"
4. 连接GitHub账号并选择你的仓库
5. 配置环境变量：
   - OPENAI_API_KEY: 你的API密钥
   - OPENAI_BASE_URL: https://api-inference.modelscope.cn/v1
6. 点击"Deploy"按钮
7. 部署完成后会获得一个公共URL

### 选项3: Heroku部署

1. 注册/登录Heroku账号
2. 安装Heroku CLI
3. 登录Heroku并部署：
   ```
   heroku login
   heroku create
   heroku config:set OPENAI_API_KEY=你的API密钥 OPENAI_BASE_URL=https://api-inference.modelscope.cn/v1
   git push heroku main
   ```

### 选项4: 使用GitHub Actions自动化部署

本项目已配置GitHub Actions工作流，可实现：
1. 自动检测代码更改
2. 运行基本测试
3. 部署到连接的服务

使用方法：
1. 在GitHub仓库的"Settings" → "Secrets and variables" → "Actions"中添加以下密钥：
   - OPENAI_API_KEY: 你的API密钥
   - VERCEL_TOKEN: 如果你想自动部署到Vercel
2. 推送代码到main分支，GitHub Actions会自动触发

### 选项2: Vercel部署

1. 注册/登录Vercel账号
2. 在项目根目录创建`vercel.json`文件：
   ```json
   {
     "builds": [
       { "src": "story_agent.py", "use": "@vercel/python" }
     ],
     "routes": [
       { "src": "/(.*)", "dest": "story_agent.py" }
     ]
   }
   ```
3. 调整`story_agent.py`，添加环境变量获取：
   ```python
   import os
   from dotenv import load_dotenv
   
   # 加载环境变量
   load_dotenv()
   
   # 修改OpenAI客户端配置
   client = openai.OpenAI(
       base_url=os.getenv('OPENAI_BASE_URL', 'https://api-inference.modelscope.cn/v1'),
       api_key=os.getenv('OPENAI_API_KEY'),
   )
   ```
4. 将项目推送到GitHub
5. 在Vercel中导入GitHub仓库
6. 在Vercel项目设置中配置环境变量

### 选项3: PythonAnywhere部署

1. 注册/登录PythonAnywhere账号
2. 在Dashboard中创建新的Web应用，选择Flask框架
3. 上传项目文件到PythonAnywhere
4. 修改WSGI配置文件指向你的应用
5. 在Web应用设置中配置环境变量

## 安全性考虑

- 不要将API密钥直接提交到GitHub
- 使用环境变量存储敏感信息
- 考虑设置API密钥的访问限制

## 许可证

MIT