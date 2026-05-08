import os
import json
import urllib.request
from pathlib import Path

content = Path("/root/.openclaw/workspace-writer-agent/wechat-extractor/output/2026-03-14/20260314085722.md").read_text(encoding="utf-8")
prompt = f"""你是「知识折叠器」。任务是执行“极端脱水”萃取，只保留干货。
请严格输出JSON，不要markdown，不要解释，不要前缀。

要求：
1. 关键证据(Evidence)：每条必须含数值、统计区间、统计对象、来源。禁止定性描写。
2. 逻辑链(Logic)：拆解为 {{条件 -> 变量变化 -> 结果}} 的原子化链条。
3. 案例锚点(Cases)：{{事件名/公司/人物 -> 关键指标变化 -> 具体动作 -> 结果}}。
4. 行动启示(Actions)：{{触发点 -> 执行动作 -> 预期指标}}。
5. 边界条件(Boundaries)：{{失效指标/市场临界值/政策限制}}。

格式：
{{{{
  "card_type": "投资机会卡",
  "three_level_tags": "一级/二级/三级",
  "title": "...",
  "summary": "一句话总摘要",
  "invariants": {{{{
    "核心判断": "1句话结论",
    "关键证据": ["原子事实/数据/指标..."],
    "逻辑链": ["A -> B -> C"],
    "案例锚点": ["公司/人物/事件 + 核心数据"],
    "行动启示": ["动作 + 指标"],
    "边界条件": ["失效情况/临界指标"]
  }}}}
}}}}

正文：
 {content} 
"""

payload = {{
    "model": "gpt-4o",
    "messages": [{{"role": "user", "content": prompt}}]
}}
req = urllib.request.Request(
    "https://api.openai.com/v1/chat/completions",
    data=json.dumps(payload).encode("utf-8"),
    headers={{
        "Content-Type": "application/json",
        "Authorization": f"Bearer {{os.getenv('OPENAI_API_KEY')}}",
    }},
    method="POST",
)
with urllib.request.urlopen(req, timeout=180) as resp:
    raw = json.loads(resp.read().decode("utf-8"))
    print(raw["choices"][0]["message"]["content"])
