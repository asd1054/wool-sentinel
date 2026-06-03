# 🦊 福利哨兵 (Wool Sentinel) — CodeWhale 任务书

> 这是给 CodeWhale 开发者的完整任务说明。
> 先读这个文件，然后按顺序完成任务。

## 项目定位

羊毛福利信息聚合与监控系统。一站式聚合多源优惠信息（RSS / 线报 / TG 频道 / 比价工具），智能分类筛选，漏洞价即时推送。

## 文档索引（按阅读顺序）

| 文件 | 内容 | 必读？ |
|------|------|--------|
| `docs/01-PRD.md` | 完整产品需求文档 | ✅ **必读** |
| `docs/02-data-sources.md` | 五大数据源总览 | ✅ **必读** |
| `docs/03-architecture.md` | 技术架构 + 数据库设计 | ✅ **必读** |
| `docs/04-gaps-and-improvements.md` | 方案完善（7个缺口已修复） | ✅ **必读** |
| `docs/05-deerflow-audit.md` | DeerFlow 审计（9个遗漏已补） | ⚠️ 参考 |
| `docs/06-existing-resources.md` | 现成资源清单（19个开源项目） | ✅ **必读** |
| `sources/*.md` | 各数据源详情 | ⚠️ 参考 |
| `scripts/*.py` | 采集参考脚本（示意，非生产代码） | ⚠️ 参考 |

## 核心思路：不重复造轮子

先读 `docs/06-existing-resources.md`。19 个开源项目可以直接复用：

**最小可行方案（2 个 Docker 搞定）：**
- `changedetection.io` → 监控商品页价格
- `RSS-to-Telegram-Bot` → RSS 订阅推 TG

**进阶方案（4 个 Docker）：**
- `FreshRSS` → RSS 聚合
- `RSSHub` → 扩展 RSS 源
- `n8n` → 数据清洗+分类+存储（可视化工作流）
- `Apprise` → 多平台推送

**只有以上方案不够时，再考虑自研。**

## 技术栈

| 组件 | 推荐 |
|------|------|
| 后端 | Python FastAPI |
| 数据库 | PostgreSQL + Redis |
| RSS 采集 | feedparser + RSSHub |
| TG Bot | telethon (采集) + python-telegram-bot (推送) |
| 推送 | Apprise（不要自己写推送模块） |
| 部署 | Docker Compose |
| 前端 | FastAPI + Jinja2 + HTMX（不写 SPA） |

## MVP 定义（第1周交付）

```
Day 1-2:  写 RSS 采集器，把值得买优惠精选的数据存进 SQLite
Day 3:    写一个最简单的 Web 页面，展示采集到的优惠列表
Day 4:    写 TG Bot，发现 S 级优惠就推一条消息
Day 5:    测试闭环：RSS 进来 → 页面展示 → TG 推送
Day 6-7:  补线报酷数据源 + 去重

→ 第 1 周结束：能看到优惠列表 + 收到 TG 推送
```

## 成功指标

- 日采集量：去重后日均 500+ 条有效优惠
- 推送打开率：> 40%
- 漏洞价时效性：从发出到推送 < 5 分钟
- 信息准确率：推送的 S 级优惠中实际可用的 > 80%

## 数据源（按优先级）

1. **什么值得买 RSS** (`https://feed.smzdm.com/youhui/`) — 最稳定的源
2. **线报酷 API** — 聚合赚客吧等内容
3. **TG 频道** — 最快通道（漏洞价首发）
4. **RSSHub** — 微博/小红书/B站/知乎扩展
5. **慢慢买** — 历史价格查询

## 常见陷阱

- TG 采集号要和推送号分离（防封）
- 先验证优惠真实性再推送（看历史价格、多源交叉验证）
- 推送频率要控制（S级不限/A级每小时汇总/B级不推送）
- 数据源健康监控（挂了自动告警）
- 垃圾信息过滤（"免费领iPhone"类诈骗）
