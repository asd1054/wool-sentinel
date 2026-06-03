# 现成资源清单 — 不用重复造轮子的东西

> 按类别整理好，每个项目都标注：⭐数、干什么用、怎么接入福利哨兵。

---

## 📡 RSS 生态（核心数据源层）

### 1. RSSHub — 万物皆可 RSS ⭐ 44k
**仓库：** `DIYgod/RSSHub`
**做什么：** 把任何网站转换成 RSS。微博、B站、小红书、知乎、微信公众平台… 3000+ 路由。
**怎么用：**
```bash
# 一键部署
docker run -d --name rsshub -p 1200:1200 diygod/rsshub

# 用它的路由订阅羊毛源
https://rsshub.app/weibo/user/6335147028   # 值得买羊毛线报 微博
https://rsshub.app/smzdm/youhui             # 什么值得买优惠精选
```
**接入方式：** 自建实例（公共实例有频率限制），然后 feedparser 采集。福利哨兵的 RSS 管线核心。

### 2. RSSHub Radar ⭐ 7.2k
**仓库：** `DIYgod/RSSHub-Radar`
**做什么：** 浏览器扩展，一键发现当前页面的 RSS 和 RSSHub 路由。
**怎么用：** 装 Chrome 扩展，逛到羊毛网站时自动提示可订阅的 RSS。
**价值：** 发现新数据源的工具，维护人员用。

### 3. FreshRSS — 自托管 RSS 阅读器 ⭐ 15.2k
**仓库：** `FreshRSS/FreshRSS`
**做什么：** 自托管的 RSS 聚合器，支持 SQLite/PostgreSQL，有 API。
**怎么用：**
```bash
docker run -d --name freshrss -p 8080:80 freshrss/freshrss
```
**接入方式：** 可以直接用 FreshRSS 的 API 替代自己写 RSS 采集器。它的 SQLite 模式零配置，部署即用。
**价值：** 如果不想写 RSS 采集代码，直接用 FreshRSS 收 RSS，再调它的 API 拿数据。

### 4. Miniflux — 极简 RSS 阅读器 ⭐ 9.3k
**仓库：** `miniflux/v2`
**做什么：** 极简 RSS 阅读器，Go 写的，单二进制部署，有 REST API。
**怎么用：**
```bash
docker run -d --name miniflux -p 8080:80 miniflux/miniflux
```
**接入方式：** 比 FreshRSS 更轻量。API 可以取所有未读条目，适合作为福利哨兵的后端 RSS 引擎。

### 5. Folo / Follow — AI RSS 阅读器 ⭐ 38k
**仓库：** `RSSNext/Folo`
**做什么：** 新一代 RSS 阅读器，支持订阅网站/B站/小红书/微博/播客。内置 AI 摘要。
**价值：** 用户端可以用 Follow 看 RSS，但福利哨兵做 Follow 不做的事（优惠评分+推送+价格监控）。

### 6. wewe-rss — 微信公众号转 RSS ⭐ 9.4k
**仓库：** `cooderl/wewe-rss`
**做什么：** 把微信公众号文章转为 RSS（基于微信读书）。
**怎么用：** Docker 部署，扫码登录微信读书即可。
**价值：** 很多羊毛线报首发在微信公众号（如"什么值得买""羊毛党"），wewe-rss 是唯一的公开采集方案。

---

## 🔔 推送通知（现成可用，不用自建）

### 7. Apprise — 统一推送库 ⭐ 16.6k
**仓库：** `caronc/apprise`
**做什么：** 一个 API 推送到几乎所有平台——TG、企业微信、Slack、Discord、邮箱、钉钉…
**怎么用：**
```python
import apprise
obj = apprise.Apprise()
obj.add('tgram://BOT_TOKEN/CHAT_ID')
obj.notify(title='🚨 漏洞价', body='AirPods Pro 仅售 1299')
```
**接入方式：** 福利哨兵不要自己写推送代码。Apprise 一行代码搞定多平台推送。
**价值：** 省掉推送模块的开发量。30+ 平台支持。

### 8. Gotify — 自托管推送服务 ⭐ 15k
**仓库：** `gotify/server`
**做什么：** 自托管的推送服务器。APP 端接收通知。
**怎么用：** Docker 部署，HTTP POST 发消息。
**接入方式：** 如果不想依赖 TG/微信，自己搭 Gotify 做推送通道。

---

## 🔍 网站/价格监控（替代自写爬虫）

### 9. changedetection.io ⭐ 31.8k
**仓库：** `dgtlmoon/changedetection.io`
**做什么：** 监控网页变化，检测到变动就发通知。支持 CSS 选择器精确提取价格。
**怎么用：**
```bash
docker run -d --name changedetection -p 5000:5000 dgtlmoon/changedetection.io
```
**接入方式：** 用它监控指定商品页面，价格变了就推通知。可以替代"F9: 自定义监控规则"的开发量。
**价值：** 这是福利哨兵 P2（自定义监控）最直接的替代方案。用户配好 URL + CSS 选择器 + 目标价，changedetection.io 全程托管。

### 10. Huginn — Agent 自动化系统 ⭐ 49.3k
**仓库：** `huginn/huginn`
**做什么：** 创建自动化 Agent——抓网页、处理数据、发通知、写数据库。全部可视化配置。
**怎么用：** Docker 部署，Web 界面配置 Agent 工作流。
**接入方式：** Huginn 一个系统就能替代福利哨兵的**采集+处理+推送**整个管线。缺点是 Ruby 写的，中文社区资源少。
**价值：** 如果开发者不想写 Python 代码，用 Huginn 搭可视化工作流更省事。

### 11. n8n — 工作流自动化 ⭐ 190k
**仓库：** `n8n-io/n8n`
**做什么：** 可视化工作流自动化平台。200+ 集成（TG/HTTP/数据库/Redis/邮箱等）。
**怎么用：**
```bash
docker run -d --name n8n -p 5678:5678 n8nio/n8n
```
**接入方式：** 比 Huginn 更现代、社区更大。可以搭工作流：RSS 采集 → 数据清洗 → TG 推送。
**价值：** 最省事的方案——200k⭐ 项目，社区插件丰富，不用写代码。

---

## 🤖 Telegram 工具

### 12. RSS-to-Telegram-Bot ⭐ 2k
**仓库：** `Rongronggg9/RSS-to-Telegram-Bot`
**做什么：** RSS 转 TG 推送，支持自定义模板、过滤关键词。
**怎么用：** Docker 部署，配 RSS 源 + Bot Token 即可。
**接入方式：** 最简单的 S 级推送方案——RSS 来了直接推 TG。福利哨兵可以用它做快速原型。

### 13. flowerss-bot ⭐ 1.8k
**仓库：** `indes/flowerss-bot`
**做什么：** 同样是 RSS → TG Bot，支持应用内阅读。
**价值：** 备选方案，功能类似。

### 14. tgcf — TG 消息转发 ⭐ 1.6k
**仓库：** `aahnik/tgcf`
**做什么：** TG 频道/群组消息自动转发，支持过滤和修改。
**怎么用：**
```bash
docker run -d aahnik/tgcf
```
**接入方式：** 采集 TG 羊毛频道时，用 tgcf 把消息转发到自己的采集频道/服务器。不用自己写 Telethon 代码。

---

## 📄 内容提取（处理优惠详情页）

### 15. newspaper4k ⭐ 1.1k
**仓库：** `AndyTheFactory/newspaper4k`
**做什么：** 从 URL 提取文章标题、正文、作者、发布时间。newspaper3k 的活跃 fork（15k⭐ 的升级版）。
**怎么用：**
```python
from newspaper import Article
article = Article('https://www.smzdm.com/p/xxx')
article.download()
article.parse()
print(article.title, article.text[:200])
```
**接入方式：** 当优惠信息只有 URL 没有详情时，用 newspaper4k 提取页面内容做分类。

### 16. trafilatura ⭐ 2k+
**仓库：** `adbar/trafilatura`
**做什么：** 比 newspaper4k 更快的正文提取，适合批量处理。
**接入方式：** 福利哨兵做内容提取时的备选方案。

---

## 📊 TG 频道导航（数据源发现）

### 17. TG-NAV ⭐ 3k+
**仓库：** `TG-NAV/tg-nav.github.io`
**做什么：** 10万+ TG 频道/群组导航，分类浏览。
**羊毛相关频道：** 直接在仓库里搜"羊毛""线报""优惠"等关键词。
**接入方式：** 手工维护羊毛频道清单的源头。

### 18. pefn/TelegramGroup ⭐ 800+
**仓库：** `pefn/TelegramGroup`
**做什么：** 1万+ TG 群组/频道收集。
**价值：** 补充 TG-NAV 未收录的羊毛频道。

---

## ⚙️ 完整替代方案（最强）

> 以下工具**单个就能替代福利哨兵的大半功能**，适合不想从零开发的人。

| 方案 | 学习成本 | 灵活度 | 维护成本 | 推荐场景 |
|------|---------|--------|---------|---------|
| **n8n** | 低（可视化） | 高 | 低 | ✅ 通用推荐，不用写代码 |
| **Huginn** | 中（Ruby） | 高 | 中 | 有 Ruby 经验的团队 |
| **changedetection.io** | 极低 | 中 | 极低 | 只做价格监控 |
| **FreshRSS + RSS-to-Telegram-Bot** | 极低 | 低 | 极低 | 只要 RSS 聚合+推送 |
| **自研（福利哨兵）** | 高 | 最高 | 中 | 需要深度定制 |

**建议搭配：**

```
最小可行方案（2 个 Docker 搞定）:
  changedetection.io → 监控商品页价格
  RSS-to-Telegram-Bot → RSS 订阅推 TG

进阶方案（4 个 Docker）:
  FreshRSS → RSS 聚合
  RSSHub → 扩展 RSS 源
  n8n → 数据清洗+分类+存储
  Apprise → 多平台推送

终极方案:
  自研福利哨兵（PRD 里写的那套）
```

---

## 总结：哪些不用自己写

| 模块 | 现成方案 | 能省多少工作量 |
|------|---------|--------------|
| RSS 采集 | RSSHub + FreshRSS/Miniflux | 省掉 100% 采集代码 |
| RSS 推 TG | RSS-to-Telegram-Bot | 省掉 100% TG Bot 代码 |
| 网页价格监控 | changedetection.io | 省掉 100% 监控代码 |
| 多平台推送 | Apprise | 省掉 90% 推送代码 |
| 工作流编排 | n8n / Huginn | 省掉 70% 后端代码 |
| 内容提取 | newspaper4k / trafilatura | 省掉 80% 解析代码 |
| TG 消息转发 | tgcf | 省掉 100% 采集代码 |
| TG 频道发现 | TG-NAV / pefn | 省掉调研时间 |
| 微信公众号 | wewe-rss | 省掉 100% 微信采集代码 |
