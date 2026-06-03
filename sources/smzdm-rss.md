# 什么值得买 RSS 数据源

> 最稳定、零成本的官方数据源。所有 RSS 地址公开可用，无需 API Key。

## 订阅地址

| 频道 | RSS URL | 说明 |
|------|---------|------|
| 全站爆料 | `https://feed.smzdm.com/` | 所有用户爆料，量最大 |
| 优惠精选 | `https://feed.smzdm.com/youhui/` | 小编精选，质量较高 ✅ 推荐 |
| 白菜专区 | `https://feed.smzdm.com/baicai/` | 9.9 元以内 |
| 海淘专区 | `https://feed.smzdm.com/haitao/` | 海外购物 |
| 资讯频道 | `https://feed.smzdm.com/zixun/` | 消费新闻 |

## 解析示例 (Python)

```python
import feedparser

feed = feedparser.parse('https://feed.smzdm.com/youhui/')
for entry in feed.entries[:5]:
    print(f"[{entry.published}] {entry.title}")
    print(f"  Link: {entry.link}")
    print(f"  Summary: {entry.summary[:100]}")
```

## 注意事项

- RSS 更新频率约 1-5 分钟，不是真正的实时
- 全站爆料噪声很大，建议从"优惠精选"入手
- 条目包含 `link`、`title`、`summary`、`published` 字段
- `summary` 含 HTML，需 strip 标签取纯文本
