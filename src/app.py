from influencer_recommender import InfluencerRecommender
from image_generator import PillowImageGenerator
from video_generator import VideoGeneratorAPI
from cache_manager import LocalCache
from db import LocalDatabase

# 初始化模块
recommender = InfluencerRecommender()
image_gen = PillowImageGenerator()
video_gen = VideoGeneratorAPI()
cache = LocalCache()
db = LocalDatabase()

def analyze_product(product_url):
    """核心分析流程"""
    # 1. 数据采集
    collector = SinglePlatformCollector()
    product_data = collector.collect(product_url)
    
    # 2. 达人推荐
    influencers = recommender.recommend(product_data)
    
    # 3. 生成商品图
    image_path = image_gen.generate(product_data)
    
    # 4. 生成视频脚本（示例）
    script = {
        "product_id": product_data["product_id"],
        "subject": product_data["title"],
        "style": "农业电商",
        "duration": "60s"
    }
    video_url = video_gen.generate(script)
    
    return {
        "influencers": influencers,
        "image": image_path,
        "video": video_url
    }

# 示例产品数据
product = {
    "product_id": "789012",
    "title": "有机认证红薯",
    "price": "￥6.99",
    "category": "农产品",
    "user_analysis": "关注健康食品的年轻家庭用户"
}

# 生成达人推荐
if __name__ == "__main__":
    result = recommender.recommend(product)
    print("达人推荐结果：", result)