import os

# 配置
CONFIG = {
    "DASHSCOPE_API_KEY": os.getenv("DASHSCOPE_API_KEY", "your-dashscope-key"),
    "MODELSCOPE_API_KEY": os.getenv("MODELSCOPE_API_KEY", "your-telecom-key"),
    "USE_LOCAL_CACHE": True,
    "DATA_DIR": os.path.join("data", "cache"),
    "IMAGE_DIR": os.path.join("data", "images"),
    "VIDEO_DIR": os.path.join("data", "videos"),
    # 阿里百炼平台配置
    "BAILIAN_API_BASE": "https://dashscope.aliyuncs.com/api/v1",
    "BAILIAN_TEXT_MODEL": "qwen-max",  # 文本生成模型
    "BAILIAN_VIDEO_MODEL": "qwen-turbo"  # 视频生成模型
}

# 确保目录存在
for dir_path in [CONFIG["DATA_DIR"], CONFIG["IMAGE_DIR"], CONFIG["VIDEO_DIR"]]:
    os.makedirs(dir_path, exist_ok=True)