# 电商智能体系统

本项目是一个基于阿里云百炼平台的电商智能体系统，可以实现选品分析、店铺运营、直播策划、达人推荐等功能。

## 功能模块

1. **选品分析**: 基于商品数据进行市场分析和用户画像分析
2. **店铺运营**: 提供店铺装修和优化建议
3. **直播策划**: 生成直播内容和互动方案
4. **达人推荐**: 根据商品特征推荐合适的达人进行推广
5. **图像生成**: 自动生成商品图片
6. **视频生成**: 生成商品宣传视频

## 技术架构

- 后端框架: FastAPI
- 前端模板: Jinja2
- AI模型: 阿里云百炼平台 (通义千问系列模型)
- 图像处理: Pillow
- 视频处理: DashScope API
- 数据存储: 本地文件缓存

## 依赖环境

- Python 3.8+
- 阿里云百炼平台API密钥

## 安装和运行

### Windows系统

1. 安装依赖:
   ```
   install.bat
   ```

2. 配置API密钥并运行:
   ```
   run.bat
   ```
   注意：需要先在run.bat中配置您的阿里云API密钥

### Linux/Unix系统

1. 创建虚拟环境并安装依赖:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

2. 创建数据目录:
   ```bash
   mkdir -p data/cache data/images data/videos
   ```

3. 配置环境变量并运行:
   ```bash
   export DASHSCOPE_API_KEY="your-dashscope-api-key"
   python -m src.main
   ```

## 部署到青云服务器

### 1. 准备工作

1. 注册青云账户并创建Ubuntu服务器实例（推荐配置：c6.large，6核12GB内存）
2. 配置安全组规则，开放端口8000
3. 通过SSH连接到服务器

### 2. 服务器环境配置

```bash
# 更新系统
sudo apt update && sudo apt upgrade -y

# 安装基础依赖
sudo apt install -y python3 python3-pip python3-venv git nginx

# 配置防火墙
sudo ufw allow ssh
sudo ufw allow http
sudo ufw allow https
sudo ufw allow 8000
sudo ufw --force enable
```

### 3. 上传代码到GitHub

在本地Windows机器上执行以下步骤：

1. 安装Git（如果尚未安装）
2. 在项目根目录初始化Git仓库:
   ```cmd
   cd D:\NYDS-TYLM
   git init
   git add .
   git commit -m "Initial commit"
   ```

3. 在GitHub上创建新仓库，然后将本地代码推送到GitHub:
   ```cmd
   git remote add origin https://github.com/yourusername/your-repo-name.git
   git branch -M main
   git push -u origin main
   ```

### 4. 在青云服务器上部署

```bash
# 克隆代码
git clone https://github.com/yourusername/your-repo-name.git
cd your-repo-name

# 创建虚拟环境并安装依赖
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# 创建数据目录
mkdir -p data/cache data/images data/videos

# 配置环境变量
export DASHSCOPE_API_KEY="your-dashscope-api-key"

# 启动应用
python -m src.main
```

### 5. 配置Nginx反向代理（可选）

创建Nginx配置文件:
```bash
sudo nano /etc/nginx/sites-available/ecommerce-agent
```

添加以下内容:
```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    }
}
```

启用配置:
```bash
sudo ln -s /etc/nginx/sites-available/ecommerce-agent /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

### 6. 使用systemd保持服务运行（可选）

创建服务文件:
```bash
sudo nano /etc/systemd/system/ecommerce-agent.service
```

添加以下内容:
```ini
[Unit]
Description=Ecommerce Agent System
After=network.target

[Service]
Type=simple
User=www-data
WorkingDirectory=/path/to/your-repo-name
Environment=DASHSCOPE_API_KEY=your-dashscope-api-key
ExecStart=/path/to/your-repo-name/venv/bin/python -m src.main
Restart=always

[Install]
WantedBy=multi-user.target
```

启动服务:
```bash
sudo systemctl daemon-reload
sudo systemctl start ecommerce-agent
sudo systemctl enable ecommerce-agent
```

## 模型使用说明

本系统使用阿里云百炼平台的以下模型：

1. **文本生成**: qwen-max 模型
   - 适用于复杂的达人推荐任务
   - 具有强大的推理和分析能力

2. **视频生成**: qwen-turbo 模型
   - 适用于短视频生成任务
   - 在效果和成本之间取得平衡

## 成本控制策略

1. 使用阿里云百炼平台免费额度
2. 实现本地缓存机制，减少重复API调用
3. 根据任务复杂度选择合适的模型
4. 图像生成使用本地Pillow库，完全免费

## 目录结构

```
.
├── config/                 # 配置文件
├── data/                   # 数据目录
│   ├── cache/              # 缓存文件
│   ├── images/             # 生成的图片
│   └── videos/             # 生成的视频
├── src/                    # 源代码
├── static/                 # 静态文件
├── templates/              # HTML模板
├── install.bat             # Windows安装脚本
├── run.bat                 # Windows运行脚本
├── requirements.txt        # Python依赖
└── setup_project.py        # 项目初始化脚本
```

## API接口

- `POST /api/product-analysis` - 选品分析
- `POST /api/shop-operation` - 店铺运营
- `POST /api/image-optimization` - 图片优化
- `POST /api/video-distribution` - 视频分发
- `POST /api/live-streaming` - 直播策划
- `POST /api/generate-content` - 内容生成

## 注意事项

1. 请妥善保管您的阿里云API密钥
2. 根据实际使用情况监控API调用次数和费用
3. 定期清理缓存文件以释放磁盘空间