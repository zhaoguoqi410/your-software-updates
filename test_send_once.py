import os
from dotenv import load_dotenv
from feishu_notifier import FeishuNotifier
from hotlist_fetcher import HotListFetcher


def test_send():
    load_dotenv()
    
    print("测试推送测试...")
    
    fetcher = HotListFetcher()
    hotlists = fetcher.fetch_all_hotlists()
    
    webhook_url = os.getenv("FEISHU_WEBHOOK_URL")
    if not webhook_url:
        print("请先在 .env 文件中配置 FEISHU_WEBHOOK_URL")
        return
    
    notifier = FeishuNotifier(webhook_url)
    
    title = "📊 昨日带货产品热榜精选（测试）"
    result = notifier.send_rich_text_message(title, hotlists)
    
    if result and result.get("code") == 0:
        print("测试推送成功！")
    else:
        print(f"测试推送失败: {result}")


if __name__ == "__main__":
    test_send()
