### 当前主任务：writing-superpowers 技能架构落地（2026-04-07）

**当前状态：**
- 已完成 `skills/writing-superpowers/` 第一版骨架生成。
- 已落地 11 个子技能：
  - using-writing-superpowers
  - writing-intake-routing
  - writing-material-ingest
  - writing-with-ljg-core
  - public-account-writing
  - official-document-writing
  - humanize-writing
  - writing-fact-check
  - public-account-review
  - official-document-review
  - writing-delivery
- 已补齐两类核心 references：
  - 公众号类：文章原型 / 原型裁决规则 / 通用风格 / khazix 可选皮肤 / 自检框架 / 技法库 / 固定输出协议 / 1500字长文模板
  - 公文类：文种 / 模板 / 语体口径 / 常见错误 / 风险边界 / 审校清单 / 固定输出协议 / 3个高频模板（通知/汇报/讲话稿）/ 通知类必填槽位
- 已完成“中段加硬”：
  - `writing-with-ljg-core` 已补 `core-brief-template.md` 与 `brief-to-structured-outline.md`，并新增 Stop Hook
  - `humanize-writing` 已补 AI 黑名单 / 重写操作 / before-after / 公文去机械味清单，并新增 Stop Hook
  - `writing-fact-check` 已补输出协议 / claim 审计矩阵 / 证据等级，并新增 Stop Hook
- 已完成“review 加硬”：
  - 两个 review 技能都改成 `Pass / Revise / Fail` 三态审核
  - 两个 review 技能都补了明确的 Pass Checklist / Revise 触发条件 / Fail 触发条件
  - 公文 review 已补 `review-output-format.md`
- 已完成“路由 + 交付加细”：
  - `writing-intake-routing` 新增 3 维路由：输入形态 / 目标文体 / 交付场景
  - 已补 `routing-decision-table.md`
  - 已补 `clarification-rules.md`
  - `writing-delivery` 已补版本协议：草稿 / 审校版 / 终稿
  - 已补交付场景表：消息 / 飞书文档 / 知识库 / 正式报送版 / 公众号发布版
- 已完成两轮真实试跑：
  - 公众号题：《为什么 AI 工作流不能只靠一个大 prompt》
  - 公文题：《关于开展4月份读书分享活动的通知》
- 当前复测结论：
  - 两条链路都已明显比上一轮稳定
  - 当前整体状态：**可稳定产出审校版，但还未正式升格为 Pass**
  - 最后暴露出的剩余明显问题是 `using-writing-superpowers` 入口顺序漏了 `humanize-writing`
  - 该问题已于本轮修复，入口已与顶层链路对齐
- 已通过打包验证：
  - `tmp/skill-dist/writing-superpowers.skill`
- 已提交 git：
  - `f90f6f0` `Add writing-superpowers skill scaffold`
  - `2c8f589` `Harden writing-superpowers review gates`
  - `d9c3f36` `Refine writing-superpowers routing and delivery`
  - `2e7a9e9` 待提交：入口顺序与复测收口修复

**当前设计结论：**
- 总体采用“前共享、后分流”架构。
- 共享层：接入、按需抓取、ljg-core 写透、humanize、fact-check、delivery。
- 分支层：公众号类 / 公文类。
- 公众号类固定协议：`ljg-core → public-account-writing → humanize → fact-check → public-account-review → delivery`
- 公文类固定协议：`ljg-core → official-document-writing → humanize → fact-check → official-document-review → delivery`
- 公众号类可选接 `voice-skin-khazix`，但不设为默认总规则。
- 公文类不走公众号式活人感链路，而走“规范 + 模板 + 审校”链路。

**下一步最值动作：**
1. 再做一轮最终复测，确认入口顺序修复后，两条链路是否可从 `Revise` 升到 `Pass`。
2. 若复测通过，进入实际安装/试用阶段；各拿 1 个真实公众号题目和 1 个真实公文题目做端到端使用。
3. 若用户要发布/分享，再进入 skill 打包分发链路。
