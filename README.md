# 带货产品热榜推送服务

每天自动推送各大平台的带货产品热榜到飞书。

## 功能

- 📊 每天早上8点自动推送
- 🔥 支持4大平台：视频号、抖音、快手、小红书
- 🏷️ 每个平台10个热门产品
- 💰 包含产品名、价格、佣金、销量信息
- 📱 通过飞书机器人推送

## 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 配置飞书Webhook

复制 `.env.example` 为 `.env`：

```bash
cp .env.example .env
```

编辑 `.env` 文件，填入你的飞书webhook地址：

```
FEISHU_WEBHOOK_URL=https://open.feishu.cn/open-apis/bot/v2/hook/your_hook_id
```

### 3. 测试推送

运行测试脚本，立即推送一次测试消息：

```bash
python test_send_once.py
```

### 4. 启动定时服务

```bash
python main.py
```

服务启动后，会在每天早上8点自动推送热榜。

## 文件说明

- `main.py` - 主程序，定时任务入口
- `feishu_notifier.py` - 飞书消息推送模块
- `hotlist_fetcher.py` - 热榜数据获取模块
- `test_send_once.py` - 一次性测试推送脚本
- `requirements.txt` - Python依赖包
- `.env.example` - 环境变量配置模板

## 如何获取飞书Webhook

1. 在飞书中创建一个群聊
2. 点击群设置 -> 群机器人 -> 添加机器人
3. 选择"自定义机器人"
4. 复制Webhook地址，填入 `.env` 文件

## 注意事项

- 当前版本使用模拟数据，如需接入真实API，请修改 `hotlist_fetcher.py` 中的 `RealAPIHotListFetcher` 类
- 保持程序运行才能接收定时推送
