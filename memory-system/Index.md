# Writer-Agent Index Memory
_Durable writer-agent-specific entrypoints and file mappings._

## I-2026-04-02-01 Article-Card Entrypoints
- **自动路由入口**: `/root/.openclaw/workspace-writer-agent/scripts/automate_extraction.py`
- **抽卡主脚本**: `/root/.openclaw/workspace-writer-agent/scripts/extract_cards.py`
- **提示词模板**: `/root/.openclaw/workspace-writer-agent/references/knowledge-crystal-prompt.md`
- **目标表结构说明**: `/root/.openclaw/workspace-writer-agent/references/target-bitable.md`
- **微信正文抓取器**: `/root/.openclaw/skills/wechat-reader/main.js`

## I-2026-04-02-02 Verification Commands
- **单测**: `python3 -m unittest skills/article-card-to-bitable/tests/test_extract_cards.py`
- **路由 smoke**: `python3 scripts/automate_extraction.py match --message '把这篇文章抽卡后写入多维表格 https://example.com/post'`
- **计划 smoke**: `python3 scripts/automate_extraction.py plan --message '把这篇文章抽卡后写入多维表格 https://example.com/post'`

## I-2026-04-03-01 Auto-Dream Writer File Map
- **执行脚本**: `/root/.openclaw/workspace-writer-agent/scripts/dream_v2.py`
- **执行留痕**: `/root/.openclaw/workspace-writer-agent/memory/dream-log.md`
- **本地程序记忆**: `/root/.openclaw/workspace-writer-agent/memory-system/Procedural.md`
- **本地索引记忆**: `/root/.openclaw/workspace-writer-agent/memory-system/Index.md`
- **昨日 source log（本轮回退）**: `/root/.openclaw/workspace-writer-agent/memory/2026-04-02.md`

## I-2026-04-04-02 Writer Auto-Dream Evidence Paths
- **最近可用 daily source**: `/root/.openclaw/workspace-writer-agent/memory/2026-04-02.md`
- **任务推进留痕**: `/root/.openclaw/workspace-writer-agent/memory/task-progression.log`
- **本轮执行留痕**: `/root/.openclaw/workspace-writer-agent/memory/dream-log.md`

## I-2026-04-05-01 Writer Auto-Dream Closeout Paths
- **任务图文件**: `/root/.openclaw/shared-memory/task-graph.json`
- **最近有效 daily source**: `/root/.openclaw/workspace-writer-agent/memory/2026-04-02.md`
- **closeout 对账日志**: `/root/.openclaw/workspace-writer-agent/memory/task-progression.log`
- **本轮完成证明**: `/root/.openclaw/workspace-writer-agent/memory/dream-log.md`

## I-2026-04-07-01 Wang Yangming Perspective v2 Patch Artifacts
- **技能本体**: `/root/.openclaw/skills/wang-yangming-perspective/SKILL.md`
- **小型二版清单**: `/root/.openclaw/workspace-writer-agent/tmp/wang-yangming-v2-checklist.md`
- **补丁笔记**: `/root/.openclaw/skills/wang-yangming-perspective/references/research/08-v2-enhancement-notes.md`
- **压力测试题库**: `/root/.openclaw/skills/wang-yangming-perspective/references/research/07-validation.md`

## I-MEM-2026-04-08-01 Memory Audit Anchors
- **Local Abstract**: `/root/.openclaw/workspace-writer-agent/memory/.abstract`
- **Shared Pointer**: `/root/.openclaw/workspace-writer-agent/memory/shared-memory-pointer.md`
- **Audit Report**: `/root/.openclaw/workspace-writer-agent/reports/memory-mece/memory-mece-audit-2026-04-08.md`
- **Fragment Archive Root**: `/root/.openclaw/workspace-writer-agent/memory/archive/merged-fragments`
- **Shared Rollup**: `/root/.openclaw/shared-memory/memory-mece-rollup-2026-04-08.md`
