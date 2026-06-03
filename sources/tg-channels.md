# Telegram 频道数据源

> TG 频道是**速度最快**的羊毛信息来源，漏洞价通常首发在这里。

## 频道发现

以下来源可用以发现羊毛类 TG 频道：

1. **GitHub 频道导航:**
   - `github.com/TG-NAV/tg-nav.github.io`
   - `github.com/pefn/TelegramGroup`
   - 搜索关键词：羊毛 / 线报 / 神价 / 优惠

2. **频道导航网站:**
   - tg频道导航站
   - 关键词搜索："TG 羊毛频道""线报频道"

## 采集方式 (Telethon)

```python
from telethon import TelegramClient

api_id = YOUR_API_ID
api_hash = 'YOUR_API_HASH'
client = TelegramClient('session', api_id, api_hash)

async def collect_channel(channel_username):
    async with client:
        async for message in client.iter_messages(channel_username, limit=50):
            if message.text:
                print(f"[{message.date}] {message.text[:100]}")
```

## 推送方式 (python-telegram-bot)

```python
from telegram import Bot

bot = Bot(token='YOUR_BOT_TOKEN')
await bot.send_message(chat_id='@your_channel', text='🚨 S级漏洞: xxx')
```

## 注意事项

- 需要 Telegram API ID 和 Hash（在 my.telegram.org 获取）
- 采集 TG 频道需要先将账号加入该频道
- 推送用 Bot Token（@BotFather 创建）
- TG 对 Bot 有频率限制（约 30 msg/s）
- 部分私人频道无法采集
