# 🦊 福利哨兵 (Wool Sentinel)

**羊毛福利信息聚合与监控系统**

一站式聚合多源优惠信息（RSS / 线报平台 / Telegram 频道 / 比价工具），智能分类筛选，漏洞价即时推送。

## 📋 项目状态

| 阶段 | 状态 | 说明 |
|------|------|------|
| 需求文档 | ✅ 完成 | 见 `docs/` 目录 |
| 数据源调研 | ✅ 完成 | 见 `sources/` 目录 |
| 参考采集脚本 | ✅ 提供 | 见 `scripts/` 目录 |
| 开发 | ⏳ 招募开发者 | 看文档开干 |

## 🏗 项目结构

```
wool-sentinel/
├── README.md              ← 本文件
├── docs/
│   ├── 01-PRD.md          ← 产品需求文档（核心）
│   ├── 02-data-sources.md ← 数据源总览
│   ├── 03-architecture.md ← 技术架构
│   └── 04-api-spec.md     ← API 设计
├── sources/
│   ├── smzdm-rss.md       ← 什么值得买 RSS 详解
│   ├── xianbaoku.md       ← 线报酷数据源
│   ├── rsshub.md          ← RSSHub 万物皆可 RSS
│   ├── tg-channels.md     ← Telegram 频道清单
│   ├── manmanbuy.md       ← 慢慢买比价接口
│   └── zhuankeba.md       ← 赚客吧社区
├── scripts/
│   ├── rss_collector.py   ← RSS 采集参考脚本
│   ├── xianbao_api.py     ← 线报酷 API 调用示例
│   ├── price_monitor.py   ← 价格监控参考
│   └── requirements.txt   ← Python 依赖
└── assets/
    └── (设计素材)
```

## 🚀 快速开始

翻 `docs/01-PRD.md` 了解全貌 → `docs/02-data-sources.md` 选数据源 → `scripts/` 有现成的采集参考。

## 📄 许可

MIT
