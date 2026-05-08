import os
import json
import urllib.request
from pathlib import Path

content = Path("/root/.openclaw/workspace-writer-agent/wechat-extractor/output/2026-03-14/20260314111956.md").read_text(encoding="utf-8")
prompt = f"""你是「知识折叠器」。基于下方正文，请将信息拆解为多个独立的原子知识卡片并输出JSON。
不要markdown，不要解释，不要前缀。
JSON Schema包含: info_type, card_type, three_level_tags, title, summary, invariants(核心判断, 关键证据, 逻辑链, 案例锚点, 行动启示, 边界条件), fold_layers(evidence, logic, cases, actions, boundaries), knowledge_links。

正文：
{content}
"""

payload = {
    "model": "gpt-4o",
    "messages": [{"role": "user", "content": prompt}]
}
req = urllib.request.Request(
    "https://api.openai.com/v1/chat/completions",
    data=json.dumps(payload).encode("utf-8"),
    headers={
        "Content-Type": "application/json",
        "Authorization": f"Bearer {os.getenv('OPENAI_API_KEY')}",
    },
    method="POST",
)
with urllib.request.urlopen(req, timeout=180) as resp:
    raw = json.loads(resp.read().decode("utf-8"))
    print(raw["choices"][0]["message"]["content"])
