# 赚客吧 / 新赚吧 数据源

> 赚客吧是国内最大的羊毛党社区之一，用户量大、线报更新快。

## 基本信息

| 项目 | 值 |
|------|-----|
| 网址 | https://www.zhuankeba.com |
| 新赚吧 | https://xinzhuankeba.com |
| 内容类型 | 用户发帖分享线报/活动/晒单 |
| 信息密度 | 高（用户会标注"神价""漏洞"） |

## 采集策略

赚客吧没有公开 API，需要 HTTP 爬虫：

```python
import httpx
from bs4 import BeautifulSoup

url = 'https://www.zhuankeba.com/forum.php?mod=guide&view=hot'
headers = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)'}

resp = httpx.get(url, headers=headers, timeout=30)
soup = BeautifulSoup(resp.text, 'html.parser')

# 解析帖子列表（需根据实际页面结构调整选择器）
for post in soup.select('.threadlist li'):
    title = post.select_one('.xst')
    if title:
        print(title.text.strip())
```

## 注意事项

- 没有公开 API，只能用爬虫
- 需处理频率限制（建议 ≥ 15min/次）
- 页面结构可能更新，选择器需维护
- 建议优先用线报酷（已经聚合了赚客吧的数据），赚客吧作为补充
- 新赚吧 (xinzhuankeba.com) 流量较小但规则更宽松
