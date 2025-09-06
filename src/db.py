import sqlite3
import os
import json
from datetime import datetime
from config import CONFIG

class LocalDatabase:
    def __init__(self):
        self.db_path = os.path.join(CONFIG["DATA_DIR"], "ecommerce.db")
        self._init_db()
    
    def _init_db(self):
        """初始化SQLite数据库（符合数据存储规范）"""
        with sqlite3.connect(self.db_path) as conn:
            conn.execute('''
                CREATE TABLE IF NOT EXISTS influencers (
                    id INTEGER PRIMARY KEY,
                    product_id TEXT,
                    influencer_id TEXT,
                    match_score REAL,
                    analysis TEXT,
                    analysis_time TEXT
                )
            ''')
    
    def save_influencer(self, product_id, influencer_data):
        """保存达人推荐结果（符合数据存储规范）"""
        with sqlite3.connect(self.db_path) as conn:
            conn.execute('''
                INSERT INTO influencers (product_id, influencer_id, match_score, analysis, analysis_time)
                VALUES (?, ?, ?, ?, ?)
            ''', (
                product_id,
                influencer_data["influencer_id"],
                influencer_data["score"],
                json.dumps(influencer_data["analysis"]),
                datetime.now().isoformat()
            ))