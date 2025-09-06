@echo off
:: 安装Python虚拟环境
python -m venv venv
call venv\Scripts\activate

:: 安装依赖
pip install -r requirements.txt --no-cache-dir

:: 创建数据目录
mkdir data\cache data\images data\videos

:: 创建前端目录
mkdir static templates

echo 安装完成，请配置API密钥后运行 run.bat