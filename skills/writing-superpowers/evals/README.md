# writing-superpowers evals

这套目录用于给 `writing-superpowers` 做回归测试，而不是做资料归档。

## 目标
- 验证新模板 / 新规则吸收后是否真的更稳
- 验证用户纠正过的问题是否不再复发
- 验证 official / public 两条分支是否同步增强

## 目录结构
- `cases/official/`：公文分支样本
- `cases/public/`：公众号分支样本
- `snapshots/`：保存回归输出快照
- `reports/`：保存回归结论
- `scorecard.md`：统一评分卡
- `sop.md`：执行 SOP

## 当前样本池
- official: 10 题
- public: 6 题
- 总计: 16 题

## 使用原则
1. 小改动跑 5 题
2. 中改动跑 10 题
3. 大改动跑全量 16 题
4. 每次至少抽 1 条用户纠正题
5. 未过 review / fact-check 的产物不能标终稿
