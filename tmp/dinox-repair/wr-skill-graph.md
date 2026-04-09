# WR-20260409-Skill-Graph-体检SOP与阈值

## 结论
共享知识库里不应该放“某一次扫描日报”，应该放可重复执行的体检方法和判定阈值。这张卡保留 Skill Graph 体检的稳定规则，并附当前一轮结果摘要。

## 卡片类型
- card_type: workflow
- workflow_name: Skill Graph 体检与碎片化治理
- goal: 用统一阈值扫描所有 SKILL.md，识别超标、缺 description、缺 references 等问题，并给出后续整改动作

## 核心命令
- `bash skills/skill-graph-auditor/auditor.sh [skills_dir]`
- `bash skills/skill-graph-auditor/fragmenter.sh <skill_name> [skills_dir]`
- `bash skills/skill-graph-auditor/validator.sh [skills_dir]`
- `bash skills/skill-graph-auditor/refine-descriptions.sh <skill_name> [skills_dir]`

## 体检阈值
### 健康阈值
- SKILL.md 行数小于 200
- SKILL.md 体积小于 8K
- 有有效 YAML description
- 大文件有 references 碎片支撑

### 警告阈值
- 行数在 200 到 400 之间
- 体积在 8K 到 16K 之间
- 大文件没有完成碎片化

### 超标阈值
- 行数超过 400
- 体积超过 16K
- 缺失 YAML description
- description 只是占位或机械截取

## 标准动作
1. 先跑 auditor，确认问题清单
2. 对超标或过胖技能跑 fragmenter
3. 碎片化后跑 validator
4. 最后手动润 description，避免占位语义污染路由

## 当前一轮结果摘要
- 扫描技能数：68
- 健康：58
- 警告：10
- 超标：0
- 缺少 YAML description：0
- 需要碎片化：0
- 当前 warning 主要集中在 SKILL.md 行数偏长、体积偏大、但尚未彻底拆到 references

## 复用场景
- 新增 skill 后做体检
- warning 长期不收敛时做治理
- 需要解释“为什么这个 skill 该碎片化”时，直接引用本卡

## 成功标准
- 能快速判断一个 skill 是否健康
- 能给出下一步整改动作
- 体检结果可以复跑、复核、复现，而不是停留在一次性日报
