# WR-20260407-writing-superpowers-工作流总览

## 结论
`writing-superpowers` 不是单个大 prompt，而是一套“先想透、再分流、再核验、再交付”的写作工作流。

## 卡片类型
- card_type: workflow
- workflow_name: writing-superpowers 总写作编排
- goal: 把不同写作任务统一接入，再按文体分流，避免公众号写法和公文写法混写

## 适用任务
- 公众号文章、个人表达长文、方法论文章
- 通知、报告、讲话稿、总结、请示、方案
- 链接、草稿、零散素材整理成正式成文
- 同时要求“想透 + 写对 + 可交付”的任务

## 固定主链路
输入 → 类型判断 → 素材抓取（如需要）→ core brief → 分支表达 → 人类化 → 事实核验 → 分支终审 → 交付

## 关键模块
### 1. intake routing
先判断这次是公众号类还是公文类，并判断输入形态与交付场景。

### 2. material ingest
只有在需要正文抓取、素材归并或转写清洗时才启用。

### 3. ljg core
统一先把观点、主线、边界、证据结构写透，生成结构化 core brief。

### 4. branch writing
- 公众号类走 `public-account-writing`
- 公文类走 `official-document-writing`

### 5. quality gate
两条分支都必须经过：
- `humanize-writing`
- `writing-fact-check`
- 对应 review
- `writing-delivery`

## 设计边界
- 不把公众号表达和公文表达混成一种口气
- 不允许跳过 core brief、fact-check 或 review 就直接宣称终稿
- 不让风格模块替代事实核验模块
- 不把“活人感”错误迁移到正式公文里

## 复用方式
当后续再遇到写作任务时，不要从零开始想流程，先判断这条链路是否适用；若适用，直接按总链路组装执行。

## 成功标准
- 用户输入先被正确分流
- 成文前有结构化 core brief
- 终稿经过事实核验和对应 review
- 最终产物既能读，又能交付，不靠临场 improvisation
