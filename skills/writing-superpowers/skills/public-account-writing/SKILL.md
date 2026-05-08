---
name: public-account-writing
description: 用在公众号类写作，包括公众号长文、个人IP表达、工具体验、现象解读、方法论文章。负责把已经写透的观点骨架转成更适合公众号阅读的表达、节奏、叙事与活人感。
---

# Public Account Writing

## 定位

这层不是从零思考，而是把已经想透的内容，翻译成适合公众号发布的文章。

## 先读这些 references

- 文章原型判断：`references/article-archetypes.md`
- 原型裁决规则：`references/archetype-selection-rules.md`
- 通用风格模式：`references/style-patterns.md`
- 1500 字长文节奏模板：`references/longform-1500-template.md`
- 固定输出协议：`references/output-protocol.md`
- 卡兹克皮肤（可选）：`references/voice-skin-khazix.md`
- 自检框架：`references/self-check-framework.md`
- 写作技法库：`references/pattern-library.md`

## 固定链路

公众号类默认严格走这条链：

```text
writing-with-ljg-core
→ public-account-writing
→ humanize-writing
→ writing-fact-check
→ public-account-review
→ writing-delivery
```

不要跳过中间任何一层。

## 工作顺序

1. 先确认文章原型
2. 原型重叠时，按 `archetype-selection-rules.md` 选 1 个主原型
3. 根据原型组织开头、推进方式和段落节奏
4. 长文优先参考 `longform-1500-template.md`
5. 默认使用通用公众号风格模式
6. 只有在明确需要时，才加载 khazix voice skin
7. 按 `output-protocol.md` 组织初稿
8. 初稿完成后，交给 `humanize-writing`
9. 再交给 `writing-fact-check`
10. 最后交给 `public-account-review`

## 最低输出要求

公众号类初稿至少要有：
- 标题方向
- 开头抓手
- 核心判断
- 2~4 个正文推进段
- 边界 / 反例 / 适用条件
- 收束段

## Stop Hook

以下任一项不满足，就不能宣称可交付：
- 没有清楚的核心判断
- 开头不能把读者带进去
- 全文只有正确废话，没有具体场景或观察
- 还残留明显 AI 套话
- 事实层还没经过 `writing-fact-check`
- 终稿没经过 `public-account-review`

## 边界

- 不替代 `writing-with-ljg-core`
- 不负责事实核验
- 不把 khazix 风格当默认总规则
- 不为了“像真人”而牺牲准确性
