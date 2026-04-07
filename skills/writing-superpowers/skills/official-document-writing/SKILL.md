---
name: official-document-writing
description: 用在公文类与正式材料写作，包括通知、请示、报告、汇报、总结、方案、发言稿、讲话稿、通报、纪要等。负责根据文种与场景，把已写透的主旨整理成规范、稳妥、层级清晰的正式文本。
---

# Official Document Writing

## 定位

公文类不是“换一种语气”，而是进入 **规范、体例、口径、风险** 主导的写作模式。

同时，这一分支新增吸收了“老笔头式”写作底层原则：
- 内容要实
- 观点要深
- 结构要清
- 标题要准
- 语言要活
- 修改要狠

## 先读这些 references

- 核心原则：`references/laobitou-core-principles.md`
- 文种判断：`references/document-types.md`
- 结构模板：`references/structure-templates.md`
- 固定输出协议：`references/output-protocol.md`
- 高频文种模板：
  - `references/template-notice.md`
  - `references/template-report.md`
  - `references/template-speech.md`
- 通知类必填槽位：`references/notice-required-slots.md`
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
2. 先读 `laobitou-core-principles.md`，确定内容、观点、结构、标题、语言的主要求
3. 选择对应模板
4. 对 brief 过短的场景，先检查是否缺少关键槽位
5. 先立总判断，再铺结构，再写措辞
6. 按正式语体重写结构与措辞
7. 对重点数据、机构名、时间、政策表述做保守处理
8. 先过 `humanize-writing`，压掉机械套话
9. 再过 `writing-fact-check`
10. 最后过 `official-document-review`

## 第一版优先支持的高频文种

1. 通知
2. 汇报 / 报告
3. 发言稿 / 讲话稿

其他文种可先借通用模板起草，再由 review 层兜底。

## 最低输出要求

公文类初稿至少要有：
- 标题
- 文种判断
- 一句总判断 / 主旨
- 正文主线
- 事项 / 情况 / 任务 / 要求中的核心块
- 风险或边界提醒（如存在）
- 适合报送还是仍需核实的说明

## 额外硬要求（本轮新增）

- 不能只有做法，没有观点
- 不能只有套话，没有事实支撑
- 不能只有结构，没有“呼吸感”
- 不能为了工整牺牲准确
- 重要讲话稿和汇报稿必须至少做一轮“结构重排”和一轮“语言压缩”

## Stop Hook

以下任一项不满足，就不能宣称可交付：
- 文种没判断清楚
- 标题和正文事项不匹配
- 没有总判断或总判断不能统领全文
- 结构主次混乱
- 口径存在明显不确定项但未标注
- 对通知类题目，关键槽位缺失却未显式列为待补项
- 讲话稿读起来不像能讲出口
- 还没经过 `writing-fact-check`
- 还没经过 `official-document-review`

## 参考说明

本技能吸收了公开公文写作项目的思路：公文需要“知识层 + 规范层 + 生成层 + 审校层”，不能只靠文风模仿；同时结合“老笔头式”写法，将内容、观点、结构、标题、语言与修改作为六个核心抓手。

## 边界

- 不追求公众号式活人聊天感
- 不输出带强烈个人 IP 痕迹的表达
- 对不确定口径宁可保守，不做冒进发挥
- 不把“鲜活”误写成“轻浮”
