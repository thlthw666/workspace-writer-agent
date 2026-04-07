---
name: using-writing-superpowers
description: 用在启动写作任务、恢复写作上下文、或需要解释 writing-superpowers 如何编排时。负责告诉系统先共享、后分流，并选择公众号类还是公文类分支。
---

# Using Writing Superpowers

## 先判断任务是不是写作链路

命中任一情况就进入本框架：
- 用户要“写 / 改 / 润色 / 重写 / 扩写 / 压缩 / 成文”
- 用户给出链接、素材、草稿，要求整理成文
- 用户要公众号文章、公文、汇报、发言稿、方案、通知等正式输出

## 核心规则

1. 先判断文章大类：公众号类 / 公文类
2. 先判断输入形态与交付场景
3. 先把内容想透，再做文体表达
4. 共享层只做通用能力，文体差异放到分支层解决
5. 终审必须按文体分别验收

## 默认调用顺序

```text
writing-intake-routing
→ （如需要）writing-material-ingest
→ writing-with-ljg-core
→ 分支表达
→ humanize-writing
→ writing-fact-check
→ 分支终审
→ writing-delivery
```

### 公众号类展开
```text
writing-intake-routing
→ （如需要）writing-material-ingest
→ writing-with-ljg-core
→ public-account-writing
→ humanize-writing
→ writing-fact-check
→ public-account-review
→ writing-delivery
```

### 公文类展开
```text
writing-intake-routing
→ （如需要）writing-material-ingest
→ writing-with-ljg-core
→ official-document-writing
→ humanize-writing
→ writing-fact-check
→ official-document-review
→ writing-delivery
```

## 避免的错误

- 不要一上来就套某种文风
- 不要把公众号类和公文类混在同一套规则里验收
- 不要跳过 `humanize-writing`
- 不要在没有核验前就宣称可交付
