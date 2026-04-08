# Writer-Agent Procedural Memory
_Durable writer-agent-specific closed-loop SOPs._

## P-2026-04-02-01 Article-Card Readiness Check
- **Condition**: Heartbeat/Auto-Dream 需要判断 article-card-to-bitable 链路是否已到“可直接调用”状态。
- **Goal**: 确认 writer-agent 的自动抽卡 → 写入 bitable 最小闭环已经跑通到可交付边缘。
- **Criteria**:
  1. `scripts/automate_extraction.py` 已具备 `match / plan / run / write-to-bitable` 入口；
  2. 路由规则明确：微信自动抓取，非微信要求先抓正文；
  3. `python3 -m unittest skills/article-card-to-bitable/tests/test_extract_cards.py` 通过；
  4. `match` 与 `plan` smoke 输出和技能文档一致。
- **Delivery**: 可把链路标记为“等待真实样本触发 run 做端到端验证”，而不是继续停留在“设计中”。
- **Verification**:
  - `python3 -m unittest skills/article-card-to-bitable/tests/test_extract_cards.py`
  - `python3 scripts/automate_extraction.py match --message '把这篇文章抽卡后写入多维表格 https://example.com/post'`
  - `python3 scripts/automate_extraction.py plan --message '把这篇文章抽卡后写入多维表格 https://example.com/post'`
- **Recipe**:
  1. 先读 `skills/article-card-to-bitable/SKILL.md` 对齐固定目标与回退路径；
  2. 再核对 `scripts/automate_extraction.py` 的默认 app/table id 与写表顺序；
  3. 跑单测 + smoke，确认不是文档先行、实现滞后；
  4. 只有在“路由、解析、写表默认参数”三者都齐时，才记录为 ready。

## P-2026-04-03-01 Writer Auto-Dream Source Fallback
- **Condition**: writer-agent 执行 `dream_v2.py` 时，今日 daily log 不存在，或脚本仅输出占位信息。
- **Goal**: 明确本轮梦境整理到底基于哪份日志、写回到哪些文件，避免“跑了脚本但没有沉淀”。
- **Criteria**:
  1. source log 必须明确记录为今日或昨日 daily log；
  2. 只抽取已形成 `goal -> criteria -> delivery` 的闭环，不重复搬运闲聊；
  3. 本地层至少更新一个 Procedural 或 Index 条目；
  4. `memory/dream-log.md` 必须留下 fallback 原因。
- **Delivery**: writer-agent 的 `memory-system/Procedural.md`、`memory-system/Index.md` 与 `memory/dream-log.md` 同步更新。
- **Verification**:
  - `python3 scripts/dream_v2.py`
  - `test -f memory/2026-04-03.md || test -f memory/2026-04-02.md`
  - `tail -n 5 memory/dream-log.md`
- **Recipe**:
  1. 先执行脚本，再判断是否需要人工回退；
  2. 若今日无日志，则以昨日 daily log 为 source，并在留痕中写明；
  3. 从 source log 中只提炼 writer-agent 可复用的闭环和入口文件；
  4. 更新完本地记忆后，再补写 dream-log，确保下次 heartbeat 能直接读到结果。

## P-2026-04-04-02 Writer Auto-Dream Evidence Ladder
- **Condition**: writer-agent 在北京时间 2026-04-04 执行 `dream_v2.py` 时，`memory/2026-04-04.md` 与 `memory/2026-04-03.md` 都不存在。
- **Goal**: 仍基于 writer-agent 最近可验证的闭环证据完成一次有效梦境整理。
- **Criteria**:
  1. 先执行 `python3 scripts/dream_v2.py`，保留原始输出；
  2. source 以 `memory/2026-04-02.md` 为最近 daily 证据，并用 `memory/task-progression.log` 中 `2026-04-02 00:30 / 02:00` 的 autodream 修复事件做交叉校验；
  3. 只提炼 writer-agent 真正闭环的事项：Auto-Dream 回退整理规则与 article-card-to-bitable 进入“等待真实样本”状态；
  4. 重复的 no-op heartbeat 不进入 durable 记忆；
  5. `memory/dream-log.md` 必须记录 `script_success / manual_fallback / artifact paths`。
- **Delivery**: writer-agent 的 Procedural/Index 更新 + 2026-04-04 dream-log 留痕。
- **Verification**:
  - `python3 scripts/dream_v2.py`
  - `grep -n "2026-04-02 00:30\|2026-04-02 02:00\|verified_progress" memory/task-progression.log`
  - `tail -n 5 memory/dream-log.md`
- **Recipe**:
  1. 先用 `memory/2026-04-02.md` 确认上一轮人工 fallback 已落地；
  2. 再从 `memory/task-progression.log` 只抓 autodream 修复 / 已验证进展事件，过滤 no-op 心跳；
  3. 共享共识写 `shared-memory/`，本地证据路径写 `memory-system/`；
  4. 追加 `memory/dream-log.md`，注明本轮是 manual fallback。

## P-2026-04-05-01 Writer Auto-Dream Closeout
- **Condition**: writer-agent 于 2026-04-05 00:00 被 heartbeat 拉起 Auto-Dream 子代理，但 `memory/2026-04-05.md` 与 `memory/2026-04-04.md` 均缺失，需要静默完成本地收口。
- **Goal**: 在 writer-agent 内完成 `脚本执行 -> source 取证 -> 分层写回 -> task-graph closeout`。
- **Criteria**:
  1. 先执行 `python3 scripts/dream_v2.py`，并把 `No logs found for today.` 视为脚本结果而非提炼成功；
  2. source 先用 `memory/2026-04-02.md` 的已验证闭环，再用 `memory/task-progression.log` 中 `2026-04-04 02:40/03:01` 与 `2026-04-05 00:00` 的 autodream 事件做 closeout 对账；
  3. 只补充 writer-agent 今日新增的闭环共识：Auto-Dream 完成后还必须回写 `task-graph.json` 收口；
  4. `memory/dream-log.md` 必须记录 `script_success / manual_fallback / task_graph_updated`。
- **Delivery**: writer-agent 的 Procedural/Index、`memory/dream-log.md` 与共享 `task-graph.json` 同步完成。
- **Verification**:
  - `python3 scripts/dream_v2.py`
  - `grep -n "2026-04-04 02:40\|2026-04-04 03:01\|2026-04-05 00:00" memory/task-progression.log`
  - `tail -n 5 memory/dream-log.md`
- **Recipe**:
  1. 先跑脚本并接受空日志返回；
  2. 用 `2026-04-02` daily log 锚定最近有效闭环，再用 task-progression 做 kickoff/completion 对账；
  3. shared 写共识，local 写 writer-agent 路径；
  4. 追加 dream-log；
  5. 最后把 `autodream-v2-evolution` phase 收口为 done/waiting_next_trigger。



## P-2026-04-06-01 Writer Auto-Dream No-New-Closure Handling
- **Condition**: writer-agent 在 2026-04-06 执行 Auto-Dream v2 时，`dream_v2.py` 返回 `No logs found for today.`，且 writer 当前主任务仍停留在“等待真实文章样本触发 run”。
- **Goal**: 在没有新增闭环的情况下完成本轮梦境整理，但不污染 writer-agent 的 durable memory。
- **Criteria**:
  1. 已执行 `python3 scripts/dream_v2.py` 并记录原始输出；
  2. 已交叉检查 `memory/task-progression.log` 与 `/root/.openclaw/shared-memory/task-graph.json`；
  3. 本轮未发现新增的 `goal -> criteria -> delivery` 闭环，只有 kickoff / no-op / waiting 证据；
  4. 因此只补最小必要规则与 `memory/dream-log.md`，不重复生成本地 Index 条目。
- **Delivery**: writer-agent 本地 Procedural 追加“无新闭环时的收口规则”，并完成本轮 dream-log / task-graph 收口。
- **Verification**:
  - `python3 scripts/dream_v2.py`
  - `grep -n "2026-04-06 01:05" /root/.openclaw/shared-memory/task-graph.json`
  - `tail -n 3 /root/.openclaw/workspace-writer-agent/memory/dream-log.md`
- **Recipe**:
  1. 先跑脚本；
  2. 再看 task-progression 与 task-graph 是否有新完成态；
  3. 若没有新闭环，就不硬造 Procedural/Index；
  4. 只留下执行证明、fallback 说明和关键路径，等待下一次真实闭环再提炼。


## P-2026-04-08-01 Writing-Superpowers Launch Closeout
- **Condition**: writer-agent 需要把一个多分支写作技能从“架构可用”推进到“可进入真实试跑”。
- **Goal**: 把 `writing-superpowers` 从概念性框架收口成可直接试跑的稳定技能包。
- **Criteria**:
  1. 先锁死总链路：`routing → （如需要）ingest → ljg-core → branch writing → humanize → fact-check → branch review → delivery`；
  2. 中段护栏必须同步补齐，尤其是 `ljg-core / humanize / fact-check / 分支模板 / review` 的模板、协议和 Stop Hook；
  3. 至少用“公众号题 + 公文题”两类真实题目回归，明确把初轮暴露的问题修回到 Pass；
  4. 只有在 `package_skill.py` 打包验证通过后，才能把状态升级为“可进入真实试跑”。
- **Delivery**: `writing-superpowers` 技能包进入可试用状态，并产出最终收口报告/归档记录供后续复用。
- **Recipe**:
  1. 先定“前共享、后分流”的骨架，再修具体分支，不边试边漂移主链；
  2. 初轮试跑先用真实题暴露缺口，重点看中段护栏，而不是只修表层措辞；
  3. 把缺口回填到 references、模板、输出协议和 review 清单，确保两条分支都能走完全链；
  4. 用打包验证收尾，避免“文档看起来完整但技能不能交付”；
  5. 最后把终测收口整理成报告，并归档到共享知识库，给后续代理提供复用入口。

## P-MEM-2026-04-08-01 Local Memory MECE Boundary
- **Condition**: 对本工作区做记忆整理、召回前置或跨轮收口时。
- **Goal**: 保持 Daily / Durable / Procedural / Index / Shared 分层清晰，不把碎片会话直接堆进长期记忆。
- **Recipe**:
  1. `memory/YYYY-MM-DD.md` 只放当天原始事实、阶段结果、checkpoint 与阻塞；
  2. `MEMORY.md` 只收稳定偏好、长期决策、长期有效事实；
  3. `memory-system/Procedural.md` / `Evolution-Rules.md` 只收可复用 SOP 与纠错规则；
  4. `memory-system/Index.md` 只登记链接、路径、ID、报告锚点；
  5. `YYYY-MM-DD-HHMM.md` 碎片先并入同日主文件，再归档到 `memory/archive/merged-fragments/YYYY-MM/`；
  6. `dream-log.md` / `working-buffer.md` / `flush-history.md` / `daily_learnings.md` 这类运行附件只留本地辅助层，不直接晋升到 Durable。
- **Delivery**: 本地 `memory/.abstract`、`shared-memory-pointer.md` 与审计报告可单点说明记忆边界。
