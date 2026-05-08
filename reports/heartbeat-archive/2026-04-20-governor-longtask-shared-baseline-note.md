# WR-20260420 Governor × Long-Task Shared Baseline

## 主题
统一 Governor 与 Long-Task 的跨代理协作边界、共享契约与默认协同模式，避免 6 个代理在不同 workspace 内各自长出近似但不一致的协议。

## 适用场景
- 需要把复杂任务交给 Governor 做治理判定，再由 Long-Task 承接执行编排
- 需要统一多代理共享的 JobSpec / 状态机 / 验收语义 / task truth 映射
- 需要判断哪些协议应沉到 shared root，哪些应继续保留在各自 workspace

## 核心结论
1. **Governor 主治理，不吞并 Long-Task**
   - Governor 负责治理、判定、验收与任务真相（task truth）口径
   - Long-Task 负责执行编排、运行态推进与交付过程管理
2. **Long-Task 主执行，不重复定义治理语义**
   - 不再自造第二套 task schema
   - 不把 visible done 冒充 accepted done
3. **Shared Protocol 层必须统一**
   - JobSpec schema
   - workorder state machine
   - acceptance contract
   - task truth mapping contract

## Shared Root 应持有的统一契约
### 应沉到 shared root 的内容
- schema 定义
- state semantic 定义
- acceptance semantic 定义
- truth mapping semantic 定义

### 继续保留在各 workspace 的内容
- 当前代理的 master task 文件
- 当前代理的 delivery 习惯
- 当前代理的 runtime state
- 兼容性 wrapper 与 adapter

## 禁止事项
- 双写 task truth
- Long-Task 自造第二套 task schema
- 用 visible done 冒充 accepted done
- Governor workspace 与 Long-Task shared core 各自维护一份近似但不一致的协议

## 推荐默认模式
### 默认协作链路
- **大于 3 步的任务**：Governor 先判定并生成 JobSpec
- **执行阶段**：Long-Task 消费 JobSpec，负责编排推进
- **收口阶段**：Governor acceptance 决定最终 done

### 升级规则
- Governor 侧已有的 JobSpec / acceptance 规范，下一步应迁入 shared root
- Long-Task 侧 adapter 只保留 wrapper / compatibility path
- runtime bridge 应逐步接入真实 register / tool / model / delivery 事件

## 复用价值
这套基线解决的是长期存在的“治理语义”和“执行语义”漂移问题。它适合作为 6 代理共享的总协议底板，用于后续 shared root、runner、bridge 真接线层的统一施工。

## 来源
- `/root/.openclaw/shared-memory/governor-longtask-integration-baseline.md`
- `/root/.openclaw/shared-memory/governor-longtask-shared-root-contract-candidate.md`
- `/root/.openclaw/shared-memory/governor-longtask-perfect-collab-baseline.md`
