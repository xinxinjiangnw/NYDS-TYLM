import requests
import json
import os
import sqlite3
from datetime import datetime
from config import CONFIG

class InfluencerRecommender:
    def __init__(self):
        # 使用阿里百炼平台的API
        self.bailian_api = "https://dashscope.aliyuncs.com/api/v1/services/aigc/text-generation/generation"
        self.headers = {
            "Authorization": f"Bearer {CONFIG['DASHSCOPE_API_KEY']}",
            "Content-Type": "application/json"
        }
        self.cache_dir = CONFIG["DATA_DIR"]
        os.makedirs(self.cache_dir, exist_ok=True)
    
    def recommend(self, product):
        """基于阿里百炼平台qwen-max模型生成达人推荐"""
        cache_key = f"influencer_{product['category']}"
        cached = self._get_cached(cache_key)
        if cached:
            return cached

        prompt = f"""
        请根据以下商品特征推荐达人：
        类目：{product['category']}
        价格区间：{product['price']}
        用户画像：{product['user_analysis']}
        请输出：
        1. 达人匹配关键词
        2. 达人画像分析
        3. 达人排序结果（按匹配度降序）
        """
        response = requests.post(
            self.bailian_api,
            headers=self.headers,
            json={
                "model": "qwen-max",  # 使用阿里百炼平台的qwen-max模型
                "input": {"prompt": prompt},
                "parameters": {
                    "max_tokens": 1500,
                    "temperature": 0.7
                }
            }
        ).json()
        
        result = {
            "recommendations": response.get("output", {}).get("text", ""),
            "timestamp": datetime.now().isoformat()
        }
        
        self._save_cache(cache_key, result)
        return result
    
    def _get_cached(self, key):
        """从本地缓存获取达人推荐结果（符合结果复用策略）"""
        cache_file = os.path.join(self.cache_dir, f"{key}.json")
        if os.path.exists(cache_file):
            with open(cache_file, 'r') as f:
                return json.load(f)
        return None
    
    def _save_cache(self, key, result):
        """将推荐结果缓存到本地（符合成本优化建议）"""
        cache_file = os.path.join(self.cache_dir, f"{key}.json")
        with open(cache_file, 'w') as f:
            json.dump(result, f, indent=2)