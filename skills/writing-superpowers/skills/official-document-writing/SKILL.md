---
name: official-document-writing
description: 用在公文类与正式材料写作，包括通知、请示、报告、汇报、总结、方案、发言稿、讲话稿、通报、纪要等。负责根据文种与场景，把已写透的主旨整理成规范、稳妥、层级清晰的正式文本。
---

# Official Document Writing

## 定位

公文类不是“换一种语气”，而是进入 **规范、体例、口径、风险** 主导的写作模式。

## 先读这些 references

- 文种判断：`references/document-types.md`
- 结构模板：`references/structure-templates.md`
- 固定输出协议：`references/output-protocol.md`
- 高频文种模板：
  - `references/template-notice.md`
  - `references/template-report.md`
  - `references/template-speech.md`
- 语体和口径：`references/tone-and-register.md`
- 常见错误：`references/common-errors.md`
- 风险边界：`references/policy-boundaries.md`
- 审校口径：`references/review-checklist.md`

## 固定链路

公文类默认严格走这条链：

```text
writing-with-ljg-core
→ official-document-writing
→ humanize-writing
→ writing-fact-check
→ official-document-review
→ writing-delivery
```

## 工作顺序

1. 先判断文种和交付对象
2. 选择对应模板
3. 按正式语体重写结构与措辞
4. 对重点数据、机构名、时间、政策表述做保守处理
5. 先过 `humanize-writing`，压掉机械套话
6. 再过 `writing-fact-check`
7. 最后过 `official-document-review`

## 第一版优先支持的高频文种

1. 通知
2. 汇报 / 报告
3. 发言稿 / 讲话稿

其他文种可先借通用模板起草，再由 review 层兜底。

## 最低输出要求

公文类初稿至少要有：
- 标题
- 文种判断
- 正文主线
- 事项 / 情况 / 任务 / 要求中的核心块
- 风险或边界提醒（如存在）
- 适合报送还是仍需核实的说明

## Stop Hook

以下任一项不满足，就不能宣称可交付：
- 文种没判断清楚
- 标题和正文事项不匹配
- 结构主次混乱
- 口径存在明显不确定项但未标注
- 还没经过 `writing-fact-check`
- 还没经过 `official-document-review`

## 参考说明

本技能吸收了公开公文写作项目的思路：公文需要“知识层 + 规范层 + 生成层 + 审校层”，不能只靠文风模仿。

## 边界

- 不追求公众号式活人聊天感
- 不输出带强烈个人 IP 痕迹的表达
- 对不确定口径宁可保守，不做冒进发挥
