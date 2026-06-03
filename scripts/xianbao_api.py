"""
线报酷 API 调用参考脚本
演示如何从线报酷获取优惠信息
"""

import httpx
import json

API_URL = "https://api.ixbk.net/v1/items"  # 需从 App 抓包确认实际地址

def fetch_xianbao(page=1, size=20):
    """获取线报列表"""
    params = {"page": page, "size": size}
    headers = {
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)",
        "Accept": "application/json",
    }
    
    try:
        resp = httpx.get(API_URL, params=params, headers=headers, timeout=15)
        resp.raise_for_status()
        return resp.json()
    except Exception as e:
        print(f"❌ 请求失败: {e}")
        return None

def classify_deal(item):
    """简单分类"""
    title = item.get("title", "").lower()
    
    if any(k in title for k in ["京东", "淘宝", "天猫", "拼多多"]):
        platform = "电商"
    elif any(k in title for k in ["爱奇艺", "腾讯视频", "优酷", "B站", "会员"]):
        platform = "会员"
    elif any(k in title for k in ["免费", "0元", "白嫖"]):
        platform = "零撸"
    else:
        platform = "其他"
    
    return platform

if __name__ == "__main__":
    data = fetch_xianbao()
    if data:
        items = data.get("data", data)  # 适配不同响应格式
        print(f"获取到 {len(items)} 条线报\n")
        
        # 按平台分类统计
        stats = {}
        for item in items:
            category = classify_deal(item)
            stats[category] = stats.get(category, 0) + 1
        
        print("分类统计:")
        for k, v in stats.items():
            print(f"  {k}: {v} 条")
        
        print("\n最新线报:")
        for item in items[:5]:
            title = item.get("title", "")
            source = item.get("source", "未知")
            print(f"  [{source}] {title[:60]}")
