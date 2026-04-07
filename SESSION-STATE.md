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
  - 公众号类：文章原型 / 通用风格 / khazix 可选皮肤 / 自检框架 / 技法库 / 固定输出协议
  - 公文类：文种 / 模板 / 语体口径 / 常见错误 / 风险边界 / 审校清单 / 固定输出协议 / 3个高频模板（通知/汇报/讲话稿）
- 已完成“自检加硬”：
  - 公众号分支新增固定链路与 Stop Hook
  - 公文分支新增固定链路与 Stop Hook
  - 两个 review 技能都改成 `Pass / Revise / Fail` 三态审核
  - 两个 review 技能都补了明确的 Pass Checklist / Revise 触发条件 / Fail 触发条件
- 已通过打包验证：
  - `tmp/skill-dist/writing-superpowers.skill`
- 已提交 git：
  - `f90f6f0` `Add writing-superpowers skill scaffold`
  - `2c8f589` `Harden writing-superpowers review gates`

**当前设计结论：**
- 总体采用“前共享、后分流”架构。
- 共享层：接入、抓取、ljg-core 写透、fact-check、delivery。
- 分支层：公众号类 / 公文类。
- 公众号类固定协议：`ljg-core → public-account-writing → humanize → fact-check → public-account-review → delivery`
- 公文类固定协议：`ljg-core → official-document-writing → humanize → fact-check → official-document-review → delivery`
- 公众号类可选接 `voice-skin-khazix`，但不设为默认总规则。
- 公文类不走公众号式活人感链路，而走“规范 + 模板 + 审校”链路。

**下一步最值动作：**
1. 给 `writing-intake-routing` 增加更细的“输入形态 × 文体 × 交付场景”决策表，减少路由歧义。
2. 给 `writing-delivery` 增加草稿 / 审校版 / 终稿的交付协议，便于真正接消息和飞书文档。
3. 视需要继续补 `official-document-writing` 的第二批高频文种：请示 / 工作方案 / 总结。
4. 如果用户确认要外部安装或发布，再进入 skill 打包发布链路。
