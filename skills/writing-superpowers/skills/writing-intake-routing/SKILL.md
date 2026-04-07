---
name: writing-intake-routing
description: 用在任何写作请求的入口分流。负责判断输入类型（链接、brief、草稿、多素材、录音转写）以及写作大类（公众号类 / 公文类），并根据交付场景决定后续应该调用哪条链路。
---

# Writing Intake Routing

## 目标

把“用户要什么”“现在手里有什么”“最后要交到哪里”先判断清楚，再决定后续动作。

## 先读

- 路由决策表：`references/routing-decision-table.md`
- 歧义处理规则：`references/clarification-rules.md`

## 路由维度

入口判断至少覆盖 3 个维度：
1. **输入形态**：链接 / brief / 草稿 / 多素材 / 录音转写
2. **目标文体**：公众号类 / 公文类
3. **交付场景**：消息回复 / 飞书文档 / 知识库 / 正式报送 / 会议发言

## 固定步骤

1. 先判输入形态
2. 再判目标文体
3. 再判交付场景
4. 根据三者组合，决定调用链路

## 默认调用结果

### 公众号类
`writing-material-ingest → writing-with-ljg-core → public-account-writing → humanize-writing → writing-fact-check → public-account-review → writing-delivery`

### 公文类
`writing-material-ingest → writing-with-ljg-core → official-document-writing → humanize-writing → writing-fact-check → official-document-review → writing-delivery`

## 歧义处理

如果同时具备两类信号：
1. 优先看 **交付场景**（发公号 / 报领导 / 上会发言）
2. 仍不明确时，只问 1 个问题，不要连问：
   - 这篇最终是用来“公众号发布”，还是“正式报送/正式发言”？

## 最低输出要求

分流结论至少写明：
- 输入形态
- 目标文体
- 交付场景
- 是否需要先抓正文 / 整理素材
- 下一步要调用哪条链路

## Stop Hook

以下任一项没判断清楚，就不要直接进入写作：
- 不知道是公众号类还是公文类
- 不知道目标交付场景
- 链接类素材还没抓正文
- 多素材还没整理出统一输入
