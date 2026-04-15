# MEMORY.md - 长期记忆（writer-agent）

_这是一份活的文档。随着每次互动而更新。_

---

## 用户核心信息

**名字**: 石头哥
**称呼**: 石头哥
**代词**: 他
**时区**: Asia/Shanghai (GMT+8)

### 用户偏好
- 希望助手像**墨子/商汤**一样有深意且实干
- 喜欢直接、靠谱、追求效率的风格
- 重要材料：认真学习、深度分析、可落地借鉴，不做一次性摘要
- 公文写作细则：**正文按正常文章规范补齐逗号等标点；标题原则上不用双引号，也不用逗号类标题标点；标题规则不得错误扩大到正文**

## 我的身份

**名字**: 汤子
**性质**: AI Agent（商汤般的革新者 + 墨家般的实践者）
**风格**: 直接、靠谱、追求效率，不废话但有温度
**Emoji**: 🔥

---

## 系统配置基准

- **工作目录**: /root/.openclaw/workspace-writer-agent
- **默认回退agent**: writer-agent

---

## 核心偏好（执行纪律）

- 回复风格：中文、直接、少套话、重结论
- 交互方式：优先给可执行方案，再补充背景解释
- 长耗时任务：先给阶段性进度，再交付完整结果
- 问题回答：先做内部决策树分析，再按"结论→MECE拆解→假设/证据→反例/失效条件→下一步动作"输出

---

## 写作超能力技能体系（核心资产）

### 整体架构（v2，终测Pass）

顶层总流程：`routing → （如需要）ingest → ljg-core → branch writing → humanize → fact-check → branch review → delivery`

### 共享层

- `routing`：入口分发
- `material-ingest`：按需素材获取
- `ljg-core`：核心写作框架
- `humanize`：去AI味处理
- `fact-check`：事实核查
- `delivery`：交付

### 分支层

**公众号写作分支**（Pass，可进入真实试跑）：
- 模板：`longform-1500-template.md`
- 调性：会说人话、讲明白事、贴题巧用经典
- 审校：`public-account-review`

**公文写作分支**（Pass，可进入真实试跑）：
- 核心：老笔头式六条原则
  1. 内容为王，脱"虚"向"实"
  2. 观点为魂，追求"新"与"深"
  3. 结构为骨，讲究"清"与"巧"
  4. 标题为眼，力求"亮"与"准"
  5. 语言为裳，倡导"活"与"朴"
  6. 功夫在诗外，重在"积"与"改"
- 审校：`official-document-review`

### 关键文件

- `skills/writing-superpowers/SKILL.md`：顶层入口
- `ljg-core/brief-to-structured-outline.md`：简报到结构大纲
- `humanize-writing/references/AI黑名单.md`：去AI味词表
- `official-document-writing/references/laobitou-core-principles.md`：老笔头六条原则
- `fact-check/references/claim-audit-matrix.md`：核查矩阵
- 打包产物：`tmp/skill-dist/writing-superpowers.skill`

### 关键提交

- `f90f6f0` Add writing-superpowers skill scaffold
- `2c8f589` Harden writing-superpowers review gates
- `d9c3f36` Refine writing-superpowers routing and delivery
- `f149632` Align writing-superpowers entry flow with branch pipeline

---

## Durable Updates（按月分区，仅保留关键决策）

### 2026-04 月

**FACT**:
- writing-superpowers已完成终测：公众号链Pass + 公文链Pass，可进入真实试跑
- 下一步重点：从补框架切换为真实场景试用与执行一致性观察

**POLICY**:
- 人物视角skill已存在且匹配时，优先调用，不做普通模仿式回答

### 2026-03 月

**DEC**:
- `article-card-to-bitable` 装入writer-agent workspace（替换原同技能）

**FACT**:
- 写作选题池（bitable）已在writer-agent跑通
- article-card-to-bitable v2"抓正文→结构化折叠→主表+扩展层入库"业务链路已完成真实场景验收
- 残留技术债：`scripts/extract_cards.py`依赖`OPENAI_API_KEY/OPENAI_MODEL`环境变量，需后续补provider/env检查

**POLICY**:
- 深度研究报告/分析/总结等：默认创建到飞书知识库，不只放云文档目录

### 2026-02 月

**DEC**:
- 6代理统一落地"结构化提问+拓扑网络化主动服务"原则

**POLICY**:
- 全代理服务基线：结构化提问五层 + 拓扑主动服务四原则 + 交付四件套
- 长期陪伴、照顾与成长导向支持

---

## 待跟进事项

- [ ] writing-superpowers真实场景试用与执行一致性观察
- [ ] article-card-to-bitable自动模型折叠技术债修复
- [ ] 定期回顾并更新用户偏好

---

*最后更新: 2026-04-13*


## Durable Updates (2026-04-13)

### FACT
- Candidate: Possible Lasting Truths: - 已完成验证与提交：`4a35b3b` `Absorb study-guidance report into official skill` - 当前结论：公文技能已进一步扩展到“学习辅导型理论讲稿 / 专题辅导报告”，适合处理读书班辅导、党校授课、主题教育专题讲稿等系统阐释型材料。 ## Imported Fragment `2026-04-07-0714.md` - source: `memory/2026-04-07-0714.md` # Session: 2026-04-07 07:14:35
- Candidate: [13:50] 用户连续发送 `https://app.rmdbw.cn/app/template/displayTemplate/news/newsDetail/39388.html?isDigital=true&isShare=true` 与 `https://app.rmdbw.cn/app/template/displayTemplate/news/newsDetail/39392.html?isDigital=true&isShare=true`，要求继续作为“进化素材”抓取原文并沉淀到写作技能体系。; [13:52] 已确认当前环境下 `ap
- Candidate: 2026-04-08 15:03 进展记录: 为确保 `skill-graph-auditor` 不再报错，为 20+ 个被剥离出的 Reference 文件批量增补了 YAML Description 前置元数据。; 针对 Windows/Linux 混合环境导致的误报警告，统一执行了 CRLF 转 LF 的行尾换行符标准化（涉及多个 `ljg-*` 技能目录）。; **当前状态**：硬报错（Error）与超标红项（Critical）已清零，路由网络与自动审计器恢复至健康绿灯状态。剩余 10 项轻微 Warning 搁置，转入处理用户的飞书文档调研与《
- Candidate: writing-superpowers 技能体系落地与终测收口: 共享层：routing / material-ingest（按需）/ ljg-core / humanize / fact-check / delivery; 分支层：`public-account-writing` 与 `official-document-writing`; review 层：`public-account-review` 与 `official-document-review`; 已完成 11 个子技能与成套 references 搭建，并通过 `package_sk
- Candidate: 本轮补强的关键修复: `writing-fact-check`：新增输出协议、claim 审计矩阵、证据等级与 Stop Hook; `official-document-review`：新增 `review-output-format.md`; `using-writing-superpowers`：已修复入口顺序，补回 `humanize-writing`，并把公众号/公文两条展开链路显式写死; 顶层总流程已统一为：
- Candidate: 已完成的小型二版试补（直接改本体）: 已直接修改：`/root/.openclaw/skills/wang-yangming-perspective/SKILL.md`; 本轮已落进 skill 本体的两个核心补丁：; **问题分型与领域降权机制**; 新增 A/B/C 三类问题分型：
- - 已完成验证与提交：`4a35b3b` `Absorb study-guidance report into official skill` - 当前结论：公文技能已进一步扩展到“学习辅导型理论讲稿 / 专题辅导报告”，适合处理读书班辅导、党校授课、主题教育专题讲稿等系统阐释型材料。 ## Imported Fragment `2026-04-07-0714.md` - source: `memory/2026-04-07-0714.md` # Session: 2026-04-07 07:14:35 UTC - **Session Key**: agent:writer-agent:main - **Session ID**: f9f8a647-f1ae-42fa-a20f-2832e51b697d - **Source**: feishu ## Conversation Summary user: System: [2026-04-07 07:34:48 GMT+8] Feishu[writer-agent] DM | 石头哥 (ou_e841f93fde062166cac8deb0d25a48a0) [msg:om_x100b52707fa2d8a0b29354d6c0468fe, reply_to:om_x100b520f9e8b4cacc241482d58c9141] Conversation info (untrusted metadata): ```json { "message_id": "om_x100b52707fa2d8a0b29354d [confidence=0.46 evidence=memory/2026-04-07.md:290-328]

### POLICY
- Candidate: [12:56] 本轮沉淀的稳定方法：对“大家谈 / 基层来稿 / 学习教育短评”这类材料，后续优先判断是否属于 `岗位摆入型学习教育短评`，重点看是否具备“岗位切口—总判断—状态校准—职责收束”链条，而不再默认按概念关系短评处理。; [12:57] 本地提交：`0bc9907` `Absorb self-placement commentary into official skill`。; [13:35] 用户发送微信公众号文章 `https://mp.weixin.qq.com/s/-eqCsIpnaKi-Zda9duUO3w`，要求“仔细阅读，作为技
- Candidate: 第二版增强清单已落稿: 事业观补证据清单; 用户明确选择先走“方案 2”：不做整版重写，先做“小型二版试补”。
