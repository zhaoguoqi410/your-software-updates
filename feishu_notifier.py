import requests
import json
from datetime import datetime


class FeishuNotifier:
    def __init__(self, webhook_url):
        self.webhook_url = webhook_url

    def send_text_message(self, content):
        data = {
            "msg_type": "text",
            "content": {
                "text": content
            }
        }
        return self._send(data)

    def send_rich_text_message(self, title, platforms_data):
        elements = []
        
        for platform, products in platforms_data.items():
            elements.append({
                "tag": "hr"
            })
            elements.append({
                "tag": "md",
                "text": f"**🔥 {platform}热榜**"
            })
            
            for idx, product in enumerate(products, 1):
                product_md = f"{idx}. 【{product['name']}】\n   价格: ¥{product['price']} | 佣金: {product['commission']} | 销量: {product['sales']}"
                elements.append({
                    "tag": "md",
                    "text": product_md
                })
        
        elements.append({
            "tag": "hr"
        })
        elements.append({
            "tag": "note",
            "elements": [
                {
                    "tag": "plain_text",
                    "text": f"📅 数据日期: {datetime.now().strftime('%Y-%m-%d')}"
                }
            ]
        })

        data = {
            "msg_type": "post",
            "content": {
                "post": {
                    "zh_cn": {
                        "title": title,
                        "content": [elements]
                    }
                }
            }
        }
        return self._send(data)

    def _send(self, data):
        try:
            response = requests.post(
                self.webhook_url,
                headers={"Content-Type": "application/json"},
                data=json.dumps(data)
            )
            return response.json()
        except Exception as e:
            print(f"发送飞书消息失败: {e}")
            return None
