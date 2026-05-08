# article-card-to-bitable 自动路由接入说明

## 1. 当前最合适的自动路由入口

仓库内最合适的入口不是某个业务函数，而是两层组合：

1. **技能匹配入口**：`skills/article-card-to-bitable/SKILL.md`
   - 用来让 writer-agent 在看到“文章链接 + 萃取/抽卡/入库意图”时优先命中本技能。
2. **运行时执行入口**：`scripts/automate_extraction.py`
   - 用来把“路由判定 → 抓取策略 → extract_cards → parse-card”串成最小闭环。

这样拆的好处是：
- 技能层负责“为什么该走这条链路”；
- 脚本层负责“命中之后怎么跑”。

## 2. 最小闭环定义

### 命中条件
用户消息同时满足：
- 含文章链接（`http(s)://...`）
- 含萃取意图词之一：`萃取 / 提炼 / 抽卡 / 入表 / 入库 / 入多维表格 / 写入多维表格 / 知识卡 / 知识晶体`

### 路由后的执行逻辑
- **微信文章**（`mp.weixin.qq.com`）
  - 直接由 `automate_extraction.py run` 自动调用 `wechat-reader`
  - 自动写出 `article.md` → 调用 `scripts/extract_cards.py extract` → `parse-card`
- **非微信文章**
  - 先由主代理用 `web_fetch` 抓正文
  - 再把本地 Markdown 路径传给 `automate_extraction.py run --article-md-path ...`

## 3. 新增脚本入口

### 3.1 路由判定
```bash
python3 scripts/automate_extraction.py match --message "把这篇文章萃取后入库 https://mp.weixin.qq.com/..."
```

返回：
- `should_route`
- `matched_url`
- `intent_terms`
- `fetch_mode`

### 3.2 执行计划
```bash
python3 scripts/automate_extraction.py plan --message "把这篇文章抽卡后写入多维表格 https://example.com/post"
```

返回：
- 当前是否能直接自动跑通
- 如果不能，缺的是哪一步（通常是 generic URL 还没抓正文）
- 建议命令

### 3.3 直接执行

#### 微信文章：
```bash
python3 scripts/automate_extraction.py run --message "把这篇文章萃取后入库 https://mp.weixin.qq.com/..."
```

#### 已有正文 Markdown：
```bash
python3 scripts/automate_extraction.py run \
  --url "https://example.com/post" \
  --article-md-path /tmp/article.md
```

## 4. 输出结果

脚本执行成功后会产出：
- `article.md`（若为微信文章自动抓取）
- `result.json`（extract 结果）
- `bitable_payload.json`（主表 + 扩展层 payload）

其中 `bitable_payload.json` 已包含：
- `bitable_main_fields`
- `bitable_extension_records`
- `bitable_card_fields`
- `bitable_legacy_fields`

## 5. 失败回退

### 5.1 路由不命中
表现：`should_route=false`

处理：
- 继续走通用写作/总结流程，不强行进入 article-card-to-bitable。

### 5.2 非微信链接但没有正文 Markdown
表现：`status=requires_prefetch`

处理：
1. 主代理先用 `web_fetch` 抓正文；
2. 存成本地 `.md`；
3. 再传 `--article-md-path` 重跑。

### 5.3 扩展层写表失败
处理：
- 不要反复重建 App；
- 先用 `bitable_card_fields` 回退到 `知识晶体库 (本体涌现版)` 单表写法。

## 6. 推荐主流程接法

writer-agent 收到用户消息后，建议按下面顺序：

1. 先由技能匹配判断是否命中 `article-card-to-bitable`
2. 命中后，调用：
   - `python3 scripts/automate_extraction.py match --message ...`
3. 若 `should_route=true`：
   - 微信链接：直接 `run`
   - 非微信链接：先 `web_fetch`，后 `run --article-md-path`
4. 拿到 `bitable_payload.json` 后，再调用 Feishu Bitable 工具写入

## 7. 本次改动覆盖到的文件

- `scripts/automate_extraction.py`
- `skills/article-card-to-bitable/scripts/automate_extraction.py`
- `skills/article-card-to-bitable/SKILL.md`
- `tests/test_automate_extraction.py`

## 8. 已知限制

当前脚本把“自动抓取”完整支持到了 **微信文章**。

对普通网页文章，自动路由已经能识别并给出执行计划，但正文抓取仍建议由主代理用一等工具 `web_fetch` 完成。这样更稳定，也符合 OpenClaw 的工具优先原则。
