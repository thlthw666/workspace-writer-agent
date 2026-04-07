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
  - 公众号类：文章原型 / 通用风格 / khazix 可选皮肤 / 自检框架 / 技法库
  - 公文类：文种 / 模板 / 语体口径 / 常见错误 / 风险边界 / 审校清单
- 已通过打包验证：
  - `tmp/skill-dist/writing-superpowers.skill`
- 已提交 git：`f90f6f0` (`Add writing-superpowers skill scaffold`)

**当前设计结论：**
- 总体采用“前共享、后分流”架构。
- 共享层：接入、抓取、ljg-core 写透、fact-check、delivery。
- 分支层：公众号类 / 公文类。
- 公众号类可选接 `voice-skin-khazix`，但不设为默认总规则。
- 公文类不走公众号式活人感链路，而走“规范 + 模板 + 审校”链路。

**下一步最值动作：**
1. 给 `public-account-writing` 增加更明确的 `ljg-core -> khazix-skin -> humanize -> review` 输出协议。
2. 把 `official-document-writing` 从“框架版”补到“可直接起草版”，至少做 3 个高频文种：通知 / 汇报 / 讲话稿。
3. 视需要继续补一个总蓝图文档，便于对外讲解与后续迭代。
