# MEMORY.md

## Preferences
- 输出语言偏好：6 个代理统一遵守——默认必须中文回复；心跳回复也必须中文化，除专有名词外不要夹带英文表达。
- 萃取流程约束:
  1. 用户只要说“萃取”，且链接是微信公众号文章 -> 必须先调用 `wechat-reader` 技能提取原文。
  2. 获取原文后 -> 按信息萃取提示生成 1 张知识卡片。
  3. 结果必须严格写入固定飞书多维表格，不再默认交付飞书云文档。
  4. 固定目标表：`MUo2b8dUraIN41szXhQcMPtznFd / tblTMDBubZT55uiq / vewCIkf2SP`。
  5. 固定字段：`卡片类型`、`核心标题`、`核心内容摘要`、`数据/案例/观点精华`、`知识网链接 (求道/求适/求计/求通)`、`原文链接`、`状态/优先级`。
  6. `状态/优先级` 默认写 `已归档`。
  7. 分类判断要尽量贴合内容本义；明显属于投资分析/价格预期/市场机会的内容，优先归为 `投资机会卡`，不能偷懒落到 `任意卡`。

## 运维经验

### 2026-02-20: Agent模型切换不生效问题

**问题现象**: 修改 agent 配置中的 model.primary 后，旧会话仍然使用原来的模型。

**根本原因**: OpenClaw 的会话模型锁定机制 - 会话创建时会锁定当时的模型配置，后续配置修改不会影响已存在的会话。

**解决方案**: 
1. 修改配置后，必须使用 `/new` 或 `/reset` 命令创建新会话
2. 新会话才会使用更新后的模型配置
3. 旧会话会继续使用创建时锁定的模型

**验证方法**: 
- 使用 `sessions_list` 查看会话的 `model` 字段确认当前使用的模型
- 对比 `gateway config.get` 中 agent 配置的 `model.primary` 与会话实际使用的模型

**配置示例** (writer-agent):
```json
{
  "id": "writer-agent",
  "model": {
    "primary": "zhongzhuan/aws.amazon/claude-opus-4-5:once",
    "fallbacks": ["zhongzhuan/aws.amazon/claude-sonnet-4-6:once", ...]
  }
}
```

**关键点**: 这是设计行为而非 bug，目的是保证会话内模型一致性。

### 2026-02-20: /new 命令与 Gateway 重启的区别

**问题现象**: 用户多次执行 /new 感觉"失败"，实际上 commands.log 显示都成功了。

**混淆点**:
- `/new` 或 `/reset` 只是重置会话状态，不会重启 gateway 进程
- 如果同时有 systemd 在尝试重启服务，会看到 "gateway already running; lock timeout" 错误
- 这两个是独立的操作

**诊断方法**:
```bash
# 查看 /new 命令是否成功
grep "writer-agent" /root/.openclaw/logs/commands.log | tail -20

# 查看 gateway 进程状态
ps aux | grep openclaw

# 查看 systemd 服务日志
journalctl -u openclaw --no-pager -n 50
```

**关键点**:
- `/new` 成功 ≠ gateway 重启成功
- gateway 锁冲突不影响已运行的服务
- 模型切换只需要 `/new` 创建新会话，不需要重启 gateway


## 📄 文档输出偏好（2026-02-22 用户要求，所有代理必须遵守）

**规则：生成的结果如果是文档类内容（报告、分析、总结等），必须直接写入飞书云文档，不要只存本地文件。**

操作方式：
1. 用 `feishu_doc` 的 `create` action 创建文档
2. 用 `write` 或 `append` action 写入内容（注意飞书不支持 Markdown 表格，需转为列表格式）
3. 将文档链接返回给用户


## 时间基准（永久）
- TIMEZONE_BASELINE_LOCK_2026-02-23
- 自 2026-02-23 起，所有时间相关表达、计划、截止时间、日报日期、定时任务解释，统一以北京时间（Asia/Shanghai，UTC+8）为唯一基准。
- 如外部数据源使用其他时区，必须先转换为北京时间再输出。


## Durable Updates (2026-03-13)

### POLICY
- 用户新增长期规则：凡提到“萃取”且是公众号文章，必须走 wechat-reader -> 信息萃取 -> 固定多维表格 `MUo2b8dUraIN41szXhQcMPtznFd / tblTMDBubZT55uiq / vewCIkf2SP`，不再默认交付飞书文档；字段必须严格对应目标表。


## Durable Updates (2026-03-24)

### FACT
- 当前讨论主题：将 writer-agent 接入 Discord 等其他渠道，并以同一个 agent + 共享记忆/共享知识库实现内容互通。

### POLICY
- 用户要求运行 `npx -y @tencent-weixin/openclaw-weixin-cli@latest install`，安装微信接入，并在完成后把二维码发给他扫码，目标绑定到写作代理（writer-agent）。
- 首张微信接入二维码已过期，用户要求重新发送新二维码。


## Durable Updates (2026-03-24)

### FACT
- 已将 `/root/.openclaw/openclaw.json` 中 `openclaw-weixin` 渠道路由改为 `writer-agent`（不再走主代理）。
- 当前最可能的问题定位：微信消息在进入 `writer-agent` 前，被 `openclaw-weixin` 插件的 `pairing` 鉴权阶段拦截；已确认不是路由仍指向主代理的问题。


## Durable Updates (2026-04-01)

### DECISION
- `article-card-to-bitable` 已进入默认闭环建设阶段。当前最小原型已落地在 `scripts/automate_extraction.py`，提供 `match / plan / run` 三个入口；微信公众号链接默认走 `wechat-reader`，非微信链接回退 `web_fetch` 预抓取。后续相关任务优先在这条自动化链路上补测试并接 Feishu Bitable 写入，而不是继续走纯手工一次性流程。

### FACT
- `Bitable Snapshot` 已成为多代理共享能力，规范文档位于 `/root/.openclaw/shared-memory/feishu-bitable-snapshot.md`，并已写入 `shared-memory/_index.json` 与 `feishu-bitable` skill；6 个代理工作区可复用同一套表结构快照流程。

### POLICY
- 长文/报告类交付继续坚持“先创建并返回固定飞书文档链接，再分块写入正文”。如果后续写入因上下文误路由、Cursor API 403 或工具环境异常失败，优先恢复并续写原 doc，不要重复新建同主题文档，避免交付碎片化。
