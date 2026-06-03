"""
RSS 采集参考脚本 — 什么值得买 + RSSHub
用途：演示如何从 RSS 源采集优惠信息
实际使用时需要接入数据库和消息队列
"""

import json
import feedparser
from datetime import datetime

# RSS 源配置
RSS_SOURCES = {
    "smzdm_youhui": "https://feed.smzdm.com/youhui/",
    "smzdm_baicai": "https://feed.smzdm.com/baicai/",
    "smzdm_all": "https://feed.smzdm.com/",
    # RSSHub 示例（自建实例地址替换为 localhost）
    "rsshub_weibo": "http://localhost:1200/weibo/user/6335147028",
}

def collect_rss(source_name, feed_url):
    """采集单个 RSS 源"""
    feed = feedparser.parse(feed_url)
    items = []
    
    for entry in feed.entries:
        item = {
            "title": entry.get("title", ""),
            "url": entry.get("link", ""),
            "summary": entry.get("summary", "")[:500],
            "published": entry.get("published", ""),
            "source": source_name,
            "collected_at": datetime.now().isoformat(),
        }
        items.append(item)
    
    return items

def deduplicate(items):
    """简单去重：相同标题+来源视为重复"""
    seen = set()
    unique = []
    for item in items:
        key = f"{item['title'][:20]}_{item.get('source', '')}"
        if key not in seen:
            seen.add(key)
            unique.append(item)
    return unique

def grade_deal(item):
    """简单的折扣评分（需结合实际价格数据）"""
    title = item["title"].lower()
    keywords_s = ["漏洞", "bug", "神价", "0元", "免费", "白嫖"]
    keywords_a = ["好价", "史低", "历史低价", "超值"]
    
    if any(k in title for k in keywords_s):
        return "S"
    if any(k in title for k in keywords_a):
        return "A"
    return "B"

if __name__ == "__main__":
    all_items = []
    
    for name, url in RSS_SOURCES.items():
        print(f"📡 采集: {name}")
        try:
            items = collect_rss(name, url)
            print(f"   获取到 {len(items)} 条")
            all_items.extend(items)
        except Exception as e:
            print(f"   ❌ 失败: {e}")
    
    # 去重
    unique = deduplicate(all_items)
    print(f"\n总计: {len(all_items)} → 去重后: {len(unique)} 条")
    
    # 展示最近 5 条
    print("\n最新 5 条:")
    for item in unique[:5]:
        grade = grade_deal(item)
        print(f"  [{grade}] {item['title'][:60]}")
        print(f"       来源: {item['source']} | 链接: {item['url'][:60]}")
