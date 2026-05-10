import os
import time
import schedule
from dotenv import load_dotenv
from feishu_notifier import FeishuNotifier
from hotlist_fetcher import HotListFetcher


def send_hotlist():
    print("开始获取热榜数据...")
    
    fetcher = HotListFetcher()
    hotlists = fetcher.fetch_all_hotlists()
    
    webhook_url = os.getenv("FEISHU_WEBHOOK_URL")
    if not webhook_url:
        print("请配置 FEISHU_WEBHOOK_URL 环境变量")
        return
    
    notifier = FeishuNotifier(webhook_url)
    
    title = "📊 昨日带货产品热榜精选"
    result = notifier.send_rich_text_message(title, hotlists)
    
    if result and result.get("code") == 0:
        print("热榜推送成功！")
    else:
        print(f"热榜推送失败: {result}")


def main():
    load_dotenv()
    
    print("带货热榜推送服务已启动...")
    print("按 Ctrl+C 停止服务")
    
    schedule.every().day.at("08:00").do(send_hotlist)
    
    while True:
        schedule.run_pending()
        time.sleep(60)


if __name__ == "__main__":
    main()
