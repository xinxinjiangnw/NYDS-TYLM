@echo off
:: 激活虚拟环境
call venv\Scripts\activate

:: 配置API密钥
set DASHSCOPE_API_KEY=your-dashscope-key
set MODELSCOPE_API_KEY=your-telecom-key

:: 启动FastAPI应用
python -m src.main