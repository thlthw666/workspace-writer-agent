# writing-superpowers 回归执行 SOP

## 小回归
适用：改 1~3 个 reference、微调模板、新增轻量规则。

步骤：
1. 抽 5 题
2. official / public 各至少 2 题
3. 必含 1 条用户纠正题
4. 按 `scorecard.md` 打分
5. 输出一页结论：Pass / Revise / Fail、风险点、是否允许合并

## 中回归
适用：吸收一个新子型、修改 routing / review / fact-check、改多处 reference。

步骤：
1. 跑 10 题
2. official 至少 6 题，public 至少 4 题
3. 必含：1 条用户纠正题、1 条旧能力题、1 条本次新增能力题
4. 汇总平均分和最低分
5. 若最低分 < 3，禁止标“稳定”

## 全量回归
适用：大规模扩模板、重构子技能职责、调整总流程、正式宣称升级完成前。

步骤：
1. 跑全量 16 题
2. 统计平均分、最低分、Pass 率、Revise 率、Fail 率、用户纠正题通过率、official / public 均值
3. 若 official / public 均值差 > 1.0，标记为“分支失衡”
4. 产出报告写入 `reports/`

## 用户纠正转回归样本
1. 先写入记忆 / 规则 / 审校项
2. 再新增一条回归样本
3. 样本标记 `origin: user_correction_case`
4. 后续每次中回归或全量回归必须抽中至少 1 条
