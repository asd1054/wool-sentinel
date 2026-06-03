# 技术架构

---

## 系统架构图

```
┌──────────────────────────────────────────────────────────────┐
│                       福利哨兵 系统架构                        │
└──────────────────────────────────────────────────────────────┘

采集层
┌──────────────┐  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐
│  RSS 采集器   │  │  线报爬虫     │  │  TG Bot      │  │  比价 API    │
│  feedparser   │  │  httpx+bs4   │  │  telethon    │  │  requests    │
└──────┬───────┘  └──────┬───────┘  └──────┬───────┘  └──────┬───────┘
       │                 │                 │                 │
       ▼                 ▼                 ▼                 ▼
┌──────────────────────────────────────────────────────────────┐
│                   消息队列 (Redis Streams)                      │
└──────────────────────────────────────────────────────────────┘
       │
       ▼
┌──────────────────────────────────────────────────────────────┐
│  处理层                                                       │
│  ├─ 去重 (MD5 + 24h 窗口)                                    │
│  ├─ 分类 (规则引擎: 关键词+正则)                               │
│  ├─ 评分 (折扣率 + S/A/B/C)                                  │
│  └─ 标签 (平台/品类/品牌)                                     │
└──────────────────────────────────────────────────────────────┘
       │
       ▼
┌──────────────────────────────────────────────────────────────┐
│  存储层                                                       │
│  ├─ PostgreSQL: 优惠信息 / 用户订阅 / 推送历史                 │
│  └─ Redis: 缓存 / 去重窗口 / 消息队列                         │
└──────────────────────────────────────────────────────────────┘
       │
       ▼
┌──────────────────────────────────────────────────────────────┐
│  展示/推送层                                                   │
│  ├─ Web 端 (FastAPI + Jinja2 + HTMX)                        │
│  ├─ TG Bot (推送通知)                                        │
│  └─ API (供第三方调用)                                        │
└──────────────────────────────────────────────────────────────┘
```

## 数据库核心表设计

### deals (优惠信息表)

```sql
CREATE TABLE deals (
  id            BIGSERIAL PRIMARY KEY,
  title         TEXT NOT NULL,              -- 标题
  content       TEXT,                        -- 详细描述
  url           TEXT NOT NULL,               -- 商品/活动链接
  platform      VARCHAR(20),                 -- taobao/jd/pdd/通用
  source        VARCHAR(50) NOT NULL,        -- 数据源: smzdm_rss/xianbaoku/tg
  source_url    TEXT,                        -- 来源链接
  price_orig    DECIMAL(10,2),               -- 原价
  price_now     DECIMAL(10,2),               -- 现价
  discount_rate DECIMAL(4,3),                -- 折扣率
  deal_type     VARCHAR(20),                 -- 漏洞价/神价/好价/会员/零撸
  grade         CHAR(1),                     -- S/A/B/C
  category      VARCHAR(30),                 -- 品类
  tags          JSONB,                       -- 标签数组
  fingerprint   VARCHAR(64) UNIQUE,          -- MD5 去重指纹
  published_at  TIMESTAMPTZ,                 -- 发布时间
  created_at    TIMESTAMPTZ DEFAULT NOW()
);

CREATE INDEX idx_deals_grade ON deals(grade);
CREATE INDEX idx_deals_published ON deals(published_at DESC);
CREATE INDEX idx_deals_source ON deals(source);
```

### subscriptions (用户订阅表)

```sql
CREATE TABLE subscriptions (
  id            BIGSERIAL PRIMARY KEY,
  user_id       BIGINT NOT NULL,
  type          VARCHAR(20),                 -- keyword/platform/grade/brand
  value         TEXT NOT NULL,
  push_channel  VARCHAR(20),                 -- tg/email/web
  created_at    TIMESTAMPTZ DEFAULT NOW()
);
```

## 部署建议

### Docker Compose

```yaml
version: '3.8'
services:
  db:
    image: postgres:16
    volumes: [pgdata:/var/lib/postgresql/data]
    environment:
      POSTGRES_DB: wool_sentinel
      POSTGRES_USER: wool
      POSTGRES_PASSWORD: ${DB_PASSWORD}

  redis:
    image: redis:7-alpine

  collector:
    build: .
    depends_on: [db, redis]
    environment:
      TG_API_ID: ${TG_API_ID}
      TG_API_HASH: ${TG_API_HASH}

  web:
    build: .
    ports: ["8000:8000"]
    depends_on: [db, redis]

volumes:
  pgdata:
```
