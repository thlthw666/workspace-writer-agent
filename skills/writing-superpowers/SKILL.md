---
name: writing-superpowers
description: 写作工作流总编排框架。用在需要把写作任务拆成“接入、分类、写透、分支表达、核验、终审、交付”完整链路时，尤其适合同时覆盖公众号类与公文类内容，而不是靠一个大 prompt 混写。
---

# Writing Superpowers

## 概述

这不是“一个会写一切的大 prompt”，而是一套 **前共享、后分流** 的写作编排框架。

核心原则：
- 先把内容想透，再决定怎么说
- 公号类和公文类 **有必要分流，但没必要分家**
- 共享层负责接入、写透、核验、交付
- 分支层负责不同文体的表达与终审

## 推荐总流程

```text
输入
→ 写作类型判断
→ 素材抓取（如需要）
→ ljg-core写透
→ 分支表达
→ humanize
→ fact-check
→ 分支review
→ 交付
```

## 已安装子技能

- `using-writing-superpowers`：总入口说明
- `writing-intake-routing`：判断输入类型与文章大类
- `writing-material-ingest`：抓取微信文章、网页与多素材
- `writing-with-ljg-core`：统一把观点、主线、边界写透
- `public-account-writing`：公众号类表达分支
- `official-document-writing`：公文类表达分支
- `humanize-writing`：人类化与去机械味
- `writing-fact-check`：事实、数字、机构名、口径核验
- `public-account-review`：公众号终审
- `official-document-review`：公文终审
- `writing-delivery`：交付到消息、文档、知识库

## 何时优先启用

当用户要求：
- 写公众号文章 / 个人 IP 长文 / 方法论长文 / 体验文 / 工具文
- 写通知 / 请示 / 汇报 / 报告 / 发言稿 / 讲话稿 / 总结 / 方案
- 把链接、素材、草稿整理成正式成文
- 对同一主题同时要求“想透 + 写对 + 交付”

## 编排规则

1. 先调用 `writing-intake-routing` 判断是 **公众号类** 还是 **公文类**，并判断输入形态与交付场景
2. 只有在需要正文抓取、素材归并或转写清洗时，才调用 `writing-material-ingest`
3. 统一经过 `writing-with-ljg-core`，先产出结构化 core brief
4. 根据文体走：
   - 公众号类 → `public-account-writing`
   - 公文类 → `official-document-writing`
5. 两条分支都统一经过：
   - `humanize-writing`
   - `writing-fact-check`
   - 对应 review
   - `writing-delivery`

## 设计边界

- 不把“公文规范”混进“公众号表达”里
- 不把“活人感”错误迁移到正式公文里
- 不把“规范稳定”过度施加到公众号文章里
- 不让任一风格模块自称已经完成事实核验
- 不允许跳过 core brief、fact-check 或 review 直接宣称终稿
