# 慢慢买 比价数据源

> 慢慢买 (manmanbuy.com) 是专业的比价网站，提供历史价格曲线和全网比价。

## 公开接口

### 历史价格查询

```
GET https://tool.manmanbuy.com/historyLowest.aspx?url=商品链接
```

| 参数 | 说明 | 示例 |
|------|------|------|
| url | 商品完整链接 | `https://item.jd.com/xxxx.html` |

返回商品的历史最低价和价格走势数据。

### 使用示例

```python
import requests

product_url = 'https://item.jd.com/100012345.html'
resp = requests.get(
    'https://tool.manmanbuy.com/historyLowest.aspx',
    params={'url': product_url}
)
print(resp.text)  # 含历史价格数据
```

## 替代方案

| 工具 | 获取方式 | 说明 |
|------|---------|------|
| 慢慢买 APP | 直接比价 | 官方 App，有历史价和降价提醒 |
| 购物党 | 浏览器插件 | 支持一键比价+历史价 |
| 喵喵折 | 网页/插件 | 轻量比价工具 |

## 注意事项

- 慢慢买的接口是公开的但文档不完善
- 建议先用浏览器打开慢慢买网站确认接口格式
- 请求频率控制在 1req/s 以内
- 历史价格数据用于交叉验证优惠是否真实
