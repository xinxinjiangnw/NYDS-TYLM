import os
import json
from datetime import timedelta, datetime
from config import CONFIG

class LocalCache:
    def __init__(self):
        self.cache_dir = CONFIG["DATA_DIR"]
        os.makedirs(self.cache_dir, exist_ok=True)
    
    def get(self, key):
        """本地缓存读取（符合结果复用策略）"""
        cache_file = os.path.join(self.cache_dir, f"{key}.json")
        if os.path.exists(cache_file):
            with open(cache_file, 'r') as f:
                data = json.load(f)
                # 检查缓存是否过期（1小时）
                if datetime.now().timestamp() - data.get("timestamp", 0) < 3600:
                    return data
        return None
    
    def set(self, key, value):
        """本地缓存写入（符合成本优化）"""
        cache_file = os.path.join(self.cache_dir, f"{key}.json")
        value["timestamp"] = datetime.now().timestamp()
        with open(cache_file, 'w') as f:
            json.dump(value, f, indent=2)