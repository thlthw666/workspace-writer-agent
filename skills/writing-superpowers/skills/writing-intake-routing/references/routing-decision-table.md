# 路由决策表

## 一、先按目标文体分流

### 命中公众号类的典型信号
- 公众号、推文、长文、读者、传播、标题、开头抓手、活人感、方法论、体验、观点文
- 目标是：更能读下去、更像人、更有表达力

### 命中公文类的典型信号
- 通知、请示、报告、汇报、总结、方案、发言稿、讲话稿、通报、纪要、公文
- 目标是：正式、稳妥、规范、口径一致、适合报送

## 二、再按输入形态决定前置动作

| 输入形态 | 前置动作 |
|---|---|
| 微信链接 | 先走 `wechat-reader` / `writing-material-ingest` |
| 普通网页链接 | 先走 `web_fetch` / `writing-material-ingest` |
| brief / 需求描述 | 直接进入 `writing-with-ljg-core` |
| 草稿 / 半成稿 | 先整理现有结构，再进入对应分支 |
| 多份素材 | 先做统一摘录和提纲 |
| 录音转写 | 先清洗口语噪音，再提纲化 |

## 三、最后按交付场景决定终点

| 交付场景 | 默认终点 |
|---|---|
| 聊天内直接给结果 | `writing-delivery` 直接消息输出 |
| 可审阅文档 | 飞书文档 / 知识库草稿版 |
| 正式报送 | 公文链 + 终稿版 |
| 会议发言 | 公文链（发言稿/讲话稿模板） |
| 公众号发布 | 公众号链 + 终稿版 |

## 四、推荐组合

### 微信链接 + 公众号发布
`material-ingest → ljg-core → public-account-writing → humanize → fact-check → public-account-review → delivery`

### brief + 正式汇报
`ljg-core → official-document-writing → humanize → fact-check → official-document-review → delivery`

### 草稿 + 想改成公众号长文
`整理草稿 → ljg-core补主线 → public-account-writing → humanize → review → delivery`

### 多素材 + 想写正式方案
`整理素材 → ljg-core定目标与步骤 → official-document-writing → fact-check → review → delivery`
