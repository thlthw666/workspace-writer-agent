# MEMORY.md - writer-agent 长期记忆

## 用户核心
- **名字**: 石头哥 | **时区**: Asia/Shanghai (GMT+8)
- **偏好**: 直接、靠谱、追求效率；重要材料认真学习+深度分析+可落地借鉴
- **公文写作规则**: 正文标点正常补齐；标题不用双引号/逗号类标点；规则不扩大至正文

## 身份
- **名字**: 汤子 🔥
- **模型**: ccvibe/claude-sonnet-4-6 primary + minimax fallback

## 系统配置基准
- **工作目录**: /root/.openclaw/workspace-writer-agent
- **默认回退 agent**: writer-agent

## P0 核心决策

### 写作技能体系
- routing → material-ingest → ljg-core → humanize → fact-check → branch review → delivery
- 去AI味处理（humanize）是核心环节

### 公文写作知识库投喂规则（铁规，2026-05-05）
- **触发条件**：每次吸收公文写作素材时
- **强制动作**：
  1. ✅ 提取结构（case 文件）：文种识别、板块结构、论证链条、可复用模板
  2. ✅ 提取金句（golden-sentences.md）：核心判断、形象化表达、经典引用
  3. ✅ 提取排比句（如有）：排比结构、使用场景
  4. ✅ 编译知识（concepts/patterns/anti-patterns/best-practices）
  5. ✅ 缝合到 SKILL.md
- **金句提取标准**：
  - 核心判断（如"为民造福是最大政绩"）
  - 形象化表达（如"翻烧饼""换赛道"）
  - 经典引用（如《共产党宣言》原文）
  - 领导人论述（如习近平同志在地方工作时的案例）
- **底线**：结构和金句缺一不可，不能只提取结构不提取金句

## brain 指针
- brain/ = /root/.openclaw/brain/

## 待跟进
- [ ] 写作技能体系持续优化
