# RSSHub 数据源

> 万物皆可 RSS。通过 RSSHub 把微博/B站/小红书/知乎等平台内容转为标准 RSS。

## 部署方式

### 官方公共实例 (免费)

```
https://rsshub.app/
```

适合小规模使用，但有频率限制。

### 自建 Docker (推荐)

```bash
docker run -d --name rsshub -p 1200:1200 diygod/rsshub
```

自建后访问：`http://localhost:1200/`

## 常用羊毛相关路由

| 目标 | RSSHub 路由 | 说明 |
|------|------------|------|
| 微博用户 | `https://rsshub.app/weibo/user/6335147028` | "值得买羊毛线报" 微博账号 |
| 微博超话 | `https://rsshub.app/weibo/user/:uid` | 找羊毛相关超话 |
| B站 UP 主 | `https://rsshub.app/bilibili/user/video/:uid` | 省钱/羊毛 UP 主 |
| 小红书博主 | `https://rsshub.app/xiaohongshu/user/:user_id` | 晒单种草博主 |
| 知乎专栏 | `https://rsshub.app/zhihu/zhuanlan/:id` | 购物指南 |
| 知乎热榜 | `https://rsshub.app/zhihu/hotlist` | 热点消费话题 |

## 使用方式

```python
import feedparser

feed = feedparser.parse('https://rsshub.app/weibo/user/6335147028')
for entry in feed.entries:
    print(entry.title, entry.link)
```

## 注意事项

- 公共实例 rsshub.app 有访问频率限制（约 10req/min）
- 生产环境建议自建实例
- 某些平台（小红书）可能需要登录 cookie
- 微博路由稳定性取决于 RSSHub 维护状态
