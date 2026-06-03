"""
价格监控参考脚本 — 演示如何查历史价格和设置到价提醒
结合慢慢买比价数据
"""

import httpx
import json
from datetime import datetime

PRICE_API = "https://tool.manmanbuy.com/historyLowest.aspx"

def check_price(product_url: str) -> dict:
    """查某商品的历史价格信息"""
    resp = httpx.get(
        PRICE_API,
        params={"url": product_url},
        headers={"User-Agent": "Mozilla/5.0"},
        timeout=15,
    )
    # 返回数据格式需根据实际响应调整
    # 慢慢买返回的是 HTML 或特定格式数据
    return {
        "url": product_url,
        "raw_response": resp.text[:500],
        "checked_at": datetime.now().isoformat(),
    }

# 用户可设的监控目标
MOCK_WATCHLIST = {
    "AirPods Pro 2": {
        "url": "https://item.jd.com/100039.html",
        "target_price": 1299,
    },
    "88VIP 续费": {
        "url": "https://vip.taobao.com/",
        "target_price": 88,
    },
}

def check_watchlist(watchlist: dict):
    """轮询监控列表"""
    for name, config in watchlist.items():
        print(f"🔍 监控: {name}")
        print(f"   目标价: ¥{config['target_price']}")
        print(f"   链接: {config['url']}")

if __name__ == "__main__":
    check_watchlist(MOCK_WATCHLIST)
