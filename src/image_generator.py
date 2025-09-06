from PIL import Image, ImageDraw, ImageFont
import os
from datetime import datetime
from config import CONFIG

class PillowImageGenerator:
    def __init__(self):
        self.default_colors = {
            "organic": (144, 238, 144),  # 浅绿色（有机）
            "premium": (255, 215, 0),    # 金色（高端）
            "sale": (255, 165, 0),      # 橙色（促销）
            "quality": (173, 216, 230)  # 浅蓝色（品质）
        }
        self.font_path = "arial.ttf"  # 需要字体文件
        self.font = self._load_font()
    
    def _load_font(self):
        """加载字体（适配Windows）"""
        try:
            return ImageFont.truetype(self.font_path, 24)
        except:
            return ImageFont.load_default()
    
    def generate(self, product):
        """使用Pillow生成商品图（符合无GPU需求）"""
        # 创建基础图片
        img = Image.new('RGB', (800, 800), color=(255, 255, 255))
        draw = ImageDraw.Draw(img)
        
        # 添加商品标题
        draw.text((50, 50), product["title"], fill=(0, 0, 0), font=self.font)
        
        # 添加价格标签
        price_color = self.default_colors.get("premium", (255, 215, 0))
        draw.text((50, 100), f"价格：{product['price']}", fill=price_color, font=self.font)
        
        # 添加产地信息
        origin_color = self.default_colors.get("organic", (144, 238, 144))
        draw.text((50, 150), f"产地：{product.get('origin', '未知')}", fill=origin_color, font=self.font)
        
        # 保存图片
        img_path = os.path.join(CONFIG["IMAGE_DIR"], f"{int(datetime.now().timestamp())}.png")
        img.save(img_path)
        return img_path