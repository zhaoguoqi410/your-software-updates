import random
from datetime import datetime, timedelta


class HotListFetcher:
    def __init__(self):
        self.platforms = ["视频号", "抖音", "快手", "小红书"]
        self.product_categories = [
            "美妆护肤", "食品零食", "家居日用", "数码电子", "服装鞋包",
            "母婴用品", "健康养生", "运动户外", "宠物用品", "珠宝配饰"
        ]
        self.product_names = [
            "玻尿酸精华液", "网红零食大礼包", "智能保温杯", "无线蓝牙耳机",
            "纯棉T恤", "婴儿纸尿裤", "益生菌粉", "瑜伽垫", "宠物零食",
            "925银耳环", "洗面奶", "坚果礼盒", "空气炸锅", "智能手环",
            "牛仔裤", "儿童玩具", "维生素片", "运动鞋", "猫砂",
            "项链吊坠", "面膜", "自热火锅", "电动牙刷", "充电宝",
            "连衣裙", "奶粉", "钙片", "健身器材", "狗粮", "手表"
        ]

    def generate_product(self):
        name = random.choice(self.product_names)
        price = round(random.uniform(9.9, 999.9), 1)
        commission = f"{random.randint(5, 30)}%"
        sales = random.randint(100, 50000)
        return {
            "name": name,
            "price": price,
            "commission": commission,
            "sales": sales
        }

    def fetch_platform_hotlist(self, platform, count=10):
        products = []
        for _ in range(count):
            product = self.generate_product()
            products.append(product)
        products.sort(key=lambda x: x["sales"], reverse=True)
        return products

    def fetch_all_hotlists(self):
        hotlists = {}
        for platform in self.platforms:
            hotlists[platform] = self.fetch_platform_hotlist(platform)
        return hotlists


class RealAPIHotListFetcher(HotListFetcher):
    def __init__(self, api_config):
        super().__init__()
        self.api_config = api_config

    def fetch_platform_hotlist(self, platform, count=10):
        try:
            return self._fetch_from_api(platform, count)
        except Exception as e:
            print(f"从API获取{platform}数据失败，使用模拟数据: {e}")
            return super().fetch_platform_hotlist(platform, count)

    def _fetch_from_api(self, platform, count):
        return super().fetch_platform_hotlist(platform, count)
