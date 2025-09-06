from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
import uvicorn

from influencer_recommender import InfluencerRecommender
from image_generator import PillowImageGenerator
from video_generator import VideoGeneratorAPI
from collector import SinglePlatformCollector

app = FastAPI(title="电商智能体系统", description="多平台电商智能体系统", version="1.0.0")

# 挂载静态文件目录
app.mount("/static", StaticFiles(directory="static"), name="static")

# 配置模板
templates = Jinja2Templates(directory="templates")

# 初始化各模块
collector = SinglePlatformCollector()
recommender = InfluencerRecommender()
image_generator = PillowImageGenerator()
video_generator = VideoGeneratorAPI()

# 主页路由
@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request):
    """主页"""
    return templates.TemplateResponse("index.html", {"request": request})

# 选品分析页面路由
@app.get("/product-analysis", response_class=HTMLResponse)
async def product_analysis_page(request: Request):
    """选品分析页面"""
    return templates.TemplateResponse("product_analysis.html", {"request": request})

# 店铺运营页面路由
@app.get("/shop-operation", response_class=HTMLResponse)
async def shop_operation_page(request: Request):
    """店铺运营页面"""
    return templates.TemplateResponse("shop_operation.html", {"request": request})

# 图片优化页面路由
@app.get("/image-optimization", response_class=HTMLResponse)
async def image_optimization_page(request: Request):
    """图片优化页面"""
    return templates.TemplateResponse("image_optimization.html", {"request": request})

# 短视频分发页面路由
@app.get("/video-distribution", response_class=HTMLResponse)
async def video_distribution_page(request: Request):
    """短视频分发页面"""
    return templates.TemplateResponse("video_distribution.html", {"request": request})

# 直播页面路由
@app.get("/live-streaming", response_class=HTMLResponse)
async def live_streaming_page(request: Request):
    """直播页面"""
    return templates.TemplateResponse("live_streaming.html", {"request": request})

# API端点
@app.post("/api/product-analysis")
async def product_analysis(data: dict):
    """选品分析API"""
    try:
        # 模拟分析结果
        result = {
            "status": "success",
            "data": {
                "score": 85,
                "marketAnalysis": "该产品在当前市场具有较好的增长潜力，特别是在年轻消费群体中需求旺盛。",
                "userProfile": "主要面向25-40岁的城市居民，注重生活品质和健康饮食。",
                "productFeatures": "天然有机、无添加、营养丰富，符合现代消费者对健康食品的需求。",
                "originAdvantages": "产地具有独特的地理和气候优势，产品质量上乘。",
                "nextSteps": "建议进一步分析竞品定价策略，并制定相应的营销方案。",
                "imageGenerationPlan": "建议采用自然风格拍摄，突出产品的有机特性，背景使用清新的绿色元素。",
                "product": data
            }
        }
        return result
    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }

@app.post("/api/shop-operation")
async def shop_operation(data: dict):
    """店铺运营API"""
    try:
        # 模拟分析结果
        result = {
            "status": "success",
            "data": {
                "score": 78,
                "competitorAnalysis": "同类店铺中，表现较好的店铺通常采用简洁明了的产品描述和高质量的图片。",
                "bestShopStyles": "优秀的店铺倾向于使用统一的视觉风格，注重品牌故事的传达。",
                "pricingStrategy": "建议采用竞争性定价策略，初期可通过优惠活动吸引用户。",
                "optimizationSuggestions": "优化产品标题关键词，增加详情页内容深度，提升用户转化率。",
                "contentGenerationPlan": "自动生成高质量的产品图片、详细描述和宣传视频，并一键上传至店铺。"
            }
        }
        return result
    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }

@app.post("/api/image-optimization")
async def image_optimization(data: dict):
    """图片优化API"""
    try:
        # 生成优化图片
        product = {
            "title": "优质农产品",
            "price": "￥99.00",
            "origin": "生态农场"
        }
        image_path = image_generator.generate(product)
        
        return {
            "status": "success",
            "image_path": "/" + image_path,
            "description": "根据您的产品特点生成的高质量图片，突出了产品的天然和优质特性。"
        }
    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }

@app.post("/api/video-distribution")
async def video_distribution(data: dict):
    """短视频分发API"""
    try:
        # 调用视频生成API
        script = {
            "product_id": data.get("product_id", "default"),
            "subject": data.get("subject", "介绍优质农产品"),
            "style": data.get("style", "农业电商"),
            "duration": data.get("duration", 5)
        }
        
        video_url = video_generator.generate(script)
        
        return {
            "status": "success",
            "video_url": video_url
        }
    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }

@app.post("/api/live-streaming")
async def live_streaming(data: dict):
    """直播API"""
    try:
        # 调用达人推荐API
        product = {
            "category": data.get("category", "农产品"),
            "price": data.get("price", "￥99.00"),
            "user_analysis": data.get("user_analysis", "关注健康食品的年轻家庭用户")
        }
        
        recommendations = recommender.recommend(product)
        
        # 模拟分析结果
        result = {
            "status": "success",
            "data": {
                "openingRemarks": "欢迎大家来到直播间！今天我将为大家介绍一款非常优质的农产品。",
                "productIntroduction": "这款产品来自我们的生态农场，无农药无化肥，保证了产品的天然和健康。",
                "interactionPlan": "在直播过程中，我们会回答大家的问题，并进行限时优惠活动。",
                "promotionStrategy": "前100名下单的用户可以享受8折优惠，并赠送精美礼品一份。",
                "closingRemarks": "感谢大家的观看和支持，记得关注我们的店铺，获取更多优惠信息。",
                "recommendedInfluencers": recommendations
            }
        }
        return result
    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }

@app.post("/api/generate-content")
async def generate_content(data: dict):
    """生成内容API"""
    try:
        # 模拟内容生成和上传
        return {
            "status": "success",
            "message": "内容已成功生成并上传至店铺"
        }
    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)