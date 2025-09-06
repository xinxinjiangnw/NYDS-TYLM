import requests
import os
import json
from datetime import datetime
from config import CONFIG

class VideoGeneratorAPI:
    def __init__(self):
        # 使用阿里百炼平台的视频生成API
        self.video_api = "https://dashscope.aliyuncs.com/api/v1/services/aigc/text2video-generation/generation"
        self.headers = {
            "Authorization": f"Bearer {CONFIG['DASHSCOPE_API_KEY']}",
            "Content-Type": "application/json"
        }
    
    def generate(self, script):
        """调用阿里百炼平台视频生成API（符合成本控制策略）"""
        # 优先使用缓存
        cache_key = f"video_{script['product_id']}"
        cached = self._get_cached(cache_key)
        if cached:
            return cached
        
        # 调用API
        payload = {
            "model": "qwen-turbo",  # 使用阿里百炼平台的视频生成模型
            "input": {
                "prompt": script["subject"],
                "negative_prompt": script.get("negative_prompt", ""),
                "style": script.get("style", "<auto>"),
                "duration": script.get("duration", 5)  # 视频时长（秒）
            },
            "parameters": {
                "width": script.get("width", 720),
                "height": script.get("height", 1280),
                "frames": script.get("frames", 25)  # 帧率
            }
        }
        
        response = requests.post(self.video_api, headers=self.headers, json=payload).json()
        video_url = response.get("output", {}).get("video_url")
        
        # 保存结果
        result = {
            "video_url": video_url,
            "timestamp": datetime.now().isoformat()
        }
        self._save_cache(cache_key, result)
        
        return video_url
    
    def _get_cached(self, key):
        """从本地缓存获取视频生成结果（符合结果复用策略）"""
        cache_file = os.path.join(CONFIG["DATA_DIR"], f"{key}.json")
        if os.path.exists(cache_file):
            with open(cache_file, 'r') as f:
                return json.load(f)
        return None
    
    def _save_cache(self, key, result):
        """将视频生成结果缓存到本地（符合成本优化）"""
        cache_file = os.path.join(CONFIG["DATA_DIR"], f"{key}.json")
        with open(cache_file, 'w') as f:
            json.dump(result, f, indent=2)