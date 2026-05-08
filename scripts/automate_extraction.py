#!/usr/bin/env python3
import argparse
import datetime as dt
import json
import re
import subprocess
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional
from urllib.parse import urlparse

TZ_SHANGHAI = dt.timezone(dt.timedelta(hours=8))
WORKSPACE_ROOT = Path(__file__).resolve().parents[1]
SKILL_DIR = WORKSPACE_ROOT / "skills" / "article-card-to-bitable"
DATA_ROOT = WORKSPACE_ROOT / "data" / "article-card-to-bitable"
WECHAT_READER = Path.home() / ".openclaw" / "skills" / "wechat-reader" / "main.js"

INTENT_TERMS = [
    "萃取",
    "提炼",
    "抽卡",
    "抽取",
    "入表",
    "入库",
    "入多维表格",
    "写入多维表格",
    "写进多维表格",
    "写入bitable",
    "录入bitable",
    "录入多维表格",
    "知识卡",
    "知识晶体",
    "卡片",
]
URL_RE = re.compile(r"https?://[^\s<>()\[\]{}\"']+")
TRAILING_PUNCTUATION = ",.;!?)]}，。！？；：】）】>"


def resolve_existing_path(*candidates: Path) -> Path:
    for candidate in candidates:
        if candidate.exists():
            return candidate
    raise FileNotFoundError(f"找不到所需文件，候选路径：{', '.join(str(c) for c in candidates)}")


EXTRACT_SCRIPT = resolve_existing_path(
    WORKSPACE_ROOT / "scripts" / "extract_cards.py",
    SKILL_DIR / "scripts" / "extract_cards.py",
)
PROMPT_FILE = resolve_existing_path(
    WORKSPACE_ROOT / "references" / "knowledge-crystal-prompt.md",
    SKILL_DIR / "references" / "knowledge-crystal-prompt.md",
)
TARGET_BITABLE = resolve_existing_path(
    WORKSPACE_ROOT / "references" / "target-bitable.md",
    SKILL_DIR / "references" / "target-bitable.md",
)


def json_dump(data: Dict[str, Any]) -> str:
    return json.dumps(data, ensure_ascii=False, indent=2)


def print_json(data: Dict[str, Any]) -> None:
    sys.stdout.write(json_dump(data) + "\n")


def normalize_url(url: str) -> str:
    return url.strip().rstrip(TRAILING_PUNCTUATION)


def extract_urls(text: str) -> List[str]:
    if not text:
        return []
    urls = []
    for match in URL_RE.findall(text):
        normalized = normalize_url(match)
        if normalized not in urls:
            urls.append(normalized)
    return urls


def detect_intent_terms(text: str) -> List[str]:
    if not text:
        return []
    found = []
    for term in INTENT_TERMS:
        if term in text and term not in found:
            found.append(term)
    return found


def choose_fetch_mode(url: str) -> Optional[str]:
    if not url:
        return None
    host = urlparse(url).netloc.lower()
    if "mp.weixin.qq.com" in host:
        return "wechat-reader"
    return "web_fetch"


def build_route_decision(message: str = "", explicit_url: str = "") -> Dict[str, Any]:
    urls = [normalize_url(explicit_url)] if explicit_url else extract_urls(message)
    matched_url = urls[0] if urls else ""
    intent_terms = detect_intent_terms(message)
    should_route = bool(matched_url and intent_terms)
    fetch_mode = choose_fetch_mode(matched_url) if matched_url else None

    reasons: List[str] = []
    if matched_url:
        reasons.append("detected_article_url")
    else:
        reasons.append("missing_url")
    if intent_terms:
        reasons.append("detected_extraction_intent")
    else:
        reasons.append("missing_extraction_intent")
    if fetch_mode:
        reasons.append(f"fetch_via_{fetch_mode}")

    return {
        "message": message,
        "matched_url": matched_url,
        "all_urls": urls,
        "intent_terms": intent_terms,
        "fetch_mode": fetch_mode,
        "should_route": should_route,
        "reasons": reasons,
        "entrypoint": str(Path(__file__).resolve()),
    }


def timestamp_slug() -> str:
    return dt.datetime.now(TZ_SHANGHAI).strftime("%Y%m%d%H%M%S")


def build_run_dir(output_dir: Optional[str] = None) -> Path:
    base = Path(output_dir) if output_dir else DATA_ROOT
    run_dir = base / timestamp_slug()
    run_dir.mkdir(parents=True, exist_ok=True)
    return run_dir


def run_command(cmd: List[str], *, cwd: Optional[Path] = None) -> str:
    result = subprocess.run(
        cmd,
        cwd=str(cwd) if cwd else None,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    if result.returncode != 0:
        stderr = result.stderr.strip()
        stdout = result.stdout.strip()
        details = stderr or stdout or "unknown error"
        raise RuntimeError(f"命令执行失败: {' '.join(cmd)}\n{details}")
    return result.stdout


def render_wechat_markdown(article: Dict[str, Any]) -> str:
    return (
        f"# {article.get('title', '')}\n\n"
        f"- 作者: {article.get('author', '')}\n"
        f"- 公众号: {article.get('nickname', '')}\n"
        f"- 发布时间: {article.get('publishTime', '')}\n"
        f"- 链接: {article.get('url', '')}\n"
        f"- 提取时间: {article.get('extractedAt', '')}\n\n"
        f"---\n\n"
        f"{article.get('content', '').strip()}\n"
    )


def fetch_wechat_article(url: str, run_dir: Path) -> Dict[str, Any]:
    if not WECHAT_READER.exists():
        raise FileNotFoundError(f"未找到 wechat-reader: {WECHAT_READER}")

    raw = run_command(["node", str(WECHAT_READER), "json", url], cwd=WORKSPACE_ROOT)
    article = json.loads(raw)
    md_path = run_dir / "article.md"
    meta_path = run_dir / "article.fetch.json"
    md_path.write_text(render_wechat_markdown(article), encoding="utf-8")
    meta_path.write_text(json_dump(article), encoding="utf-8")

    return {
        "mode": "wechat-reader",
        "article_title": article.get("title", "") or md_path.stem,
        "article_url": article.get("url", "") or url,
        "published_time": article.get("publishTime", ""),
        "markdown_path": str(md_path),
        "metadata_path": str(meta_path),
        "author": article.get("author", ""),
        "nickname": article.get("nickname", ""),
    }


def build_extract_command(
    md_path: Path,
    article_title: str,
    article_url: str,
    published_time: str,
    result_path: Path,
    args: argparse.Namespace,
) -> List[str]:
    cmd = [
        sys.executable,
        str(EXTRACT_SCRIPT),
        "extract",
        "--input",
        str(md_path),
        "--prompt-file",
        str(PROMPT_FILE),
        "--article-title",
        article_title,
        "--article-url",
        article_url,
        "--published-time",
        published_time,
        "--output",
        str(result_path),
    ]

    if getattr(args, "backend", None):
        cmd.extend(["--backend", args.backend])
    if getattr(args, "api_key", None):
        cmd.extend(["--api-key", args.api_key])
    if getattr(args, "base_url", None):
        cmd.extend(["--base-url", args.base_url])
    if getattr(args, "model", None):
        cmd.extend(["--model", args.model])
    if getattr(args, "openclaw_agent", None):
        cmd.extend(["--openclaw-agent", args.openclaw_agent])
    if getattr(args, "openclaw_timeout", None) is not None:
        cmd.extend(["--openclaw-timeout", str(args.openclaw_timeout)])
    if getattr(args, "openclaw_thinking", None):
        cmd.extend(["--openclaw-thinking", args.openclaw_thinking])
    if getattr(args, "temperature", None) is not None:
        cmd.extend(["--temperature", str(args.temperature)])
    if getattr(args, "dry_run", False):
        cmd.append("--dry-run")
    return cmd


def build_parse_command(result_path: Path, article_title: str, article_url: str, published_time: str, payload_path: Path) -> List[str]:
    return [
        sys.executable,
        str(EXTRACT_SCRIPT),
        "parse-card",
        "--card-file",
        str(result_path),
        "--article-title",
        article_title,
        "--article-url",
        article_url,
        "--published-time",
        published_time,
        "--output",
        str(payload_path),
    ]


def build_execution_plan(route: Dict[str, Any], args: argparse.Namespace) -> Dict[str, Any]:
    article_md_path = getattr(args, "article_md_path", None)
    can_auto_run = False
    next_action = ""

    if article_md_path:
        can_auto_run = True
        next_action = "已有正文 Markdown，直接运行 automate_extraction.py run 即可。"
    elif route.get("fetch_mode") == "wechat-reader":
        can_auto_run = True
        next_action = "微信文章可由 automate_extraction.py run 自动调用 wechat-reader 抓取。"
    elif route.get("fetch_mode") == "web_fetch":
        next_action = (
            "非微信文章需先由主代理调用 web_fetch 抓正文，再把生成的 Markdown 路径通过 --article-md-path 传回 run。"
        )

    return {
        "route": route,
        "can_auto_run": can_auto_run,
        "article_md_path": article_md_path,
        "extract_script": str(EXTRACT_SCRIPT),
        "prompt_file": str(PROMPT_FILE),
        "target_bitable_reference": str(TARGET_BITABLE),
        "next_action": next_action,
        "suggested_commands": {
            "match": f"python3 {Path(__file__).resolve()} match --message '<用户原话>'",
            "plan": f"python3 {Path(__file__).resolve()} plan --message '<用户原话>'",
            "run_with_md": f"python3 {Path(__file__).resolve()} run --url '<文章链接>' --article-md-path /path/to/article.md",
            "run_wechat": f"python3 {Path(__file__).resolve()} run --message '<带微信文章链接和萃取意图的原话>'",
        },
    }


def run_pipeline(args: argparse.Namespace) -> Dict[str, Any]:
    route = build_route_decision(args.message or "", args.url or "")
    run_dir = build_run_dir(args.output_dir)

    fetch_result: Dict[str, Any]
    if args.article_md_path:
        md_path = Path(args.article_md_path)
        if not md_path.exists():
            raise FileNotFoundError(f"正文 Markdown 不存在: {md_path}")
        fetch_result = {
            "mode": "provided-md",
            "article_title": args.article_title or md_path.stem,
            "article_url": args.url or route.get("matched_url", ""),
            "published_time": args.published_time or "",
            "markdown_path": str(md_path),
            "metadata_path": "",
        }
    elif route.get("fetch_mode") == "wechat-reader":
        fetch_result = fetch_wechat_article(route["matched_url"], run_dir)
    else:
        return {
            "status": "requires_prefetch",
            "route": route,
            "run_dir": str(run_dir),
            "reason": "当前只支持微信文章自动抓取；其他 URL 需先用 web_fetch 抓正文。",
            "required_input": "--article-md-path",
        }

    article_title = args.article_title or fetch_result.get("article_title", "") or Path(fetch_result["markdown_path"]).stem
    article_url = args.url or fetch_result.get("article_url", "") or route.get("matched_url", "")
    published_time = args.published_time or fetch_result.get("published_time", "")

    result_path = run_dir / "result.json"
    payload_path = run_dir / "bitable_payload.json"

    extract_cmd = build_extract_command(
        Path(fetch_result["markdown_path"]),
        article_title,
        article_url,
        published_time,
        result_path,
        args,
    )
    parse_cmd = build_parse_command(result_path, article_title, article_url, published_time, payload_path)

    run_command(extract_cmd, cwd=WORKSPACE_ROOT)

    result_payload = json.loads(result_path.read_text(encoding="utf-8"))
    if getattr(args, "dry_run", False):
        return {
            "status": "dry-run",
            "route": route,
            "run_dir": str(run_dir),
            "fetch": fetch_result,
            "extract_result_path": str(result_path),
            "prompt_preview": (result_payload.get("prompt") or "")[:1000],
            "note": "dry-run 仅验证路由、抓取和 prompt 渲染，不执行 parse-card。",
        }

    parsed_payload = result_payload.get("parsed")
    if isinstance(parsed_payload, dict) and parsed_payload.get("bitable_main_fields"):
        payload_path.write_text(json_dump(parsed_payload), encoding="utf-8")
    else:
        run_command(parse_cmd, cwd=WORKSPACE_ROOT)
    bitable_payload = json.loads(payload_path.read_text(encoding="utf-8"))

    return {
        "status": "ok",
        "route": route,
        "run_dir": str(run_dir),
        "fetch": fetch_result,
        "extract_result_path": str(result_path),
        "payload_path": str(payload_path),
        "payload_preview": {
            "main_fields_keys": sorted((bitable_payload.get("bitable_main_fields") or {}).keys()),
            "extension_tables": sorted((bitable_payload.get("bitable_extension_records") or {}).keys()),
        },
        "model": result_payload.get("model", ""),
        "next_step": {
            "tool": "feishu_bitable_app_table_record.create",
            "app_token": "MUo2b8dUraIN41szXhQcMPtznFd",
            "table_id": "tblc4fwXuEssRPnQ",
            "note": "主表写入后，再按 bitable_extension_records 分表 batch_create；若扩展层失败，则回退到 bitable_card_fields 单表写法。",
        },
    }


def command_match(args: argparse.Namespace) -> int:
    print_json(build_route_decision(args.message, args.url or ""))
    return 0


def command_plan(args: argparse.Namespace) -> int:
    route = build_route_decision(args.message, args.url or "")
    print_json(build_execution_plan(route, args))
    return 0


def command_run(args: argparse.Namespace) -> int:
    result = run_pipeline(args)
    print_json(result)
    return 0


def call_bitable_tool(tool_name: str, params: Dict[str, Any]) -> Dict[str, Any]:
    # In OpenClaw environment, we should use 'openclaw call-tool' but since we are IN the agent,
    # we prefer generating the action JSON for the agent to execute, OR we can use subprocess
    # to call the CLI if configured. However, a cleaner way for a script is to output
    # the intended tool call so the agent can see it.
    # For this subagent, I will implement a version that uses 'openclaw call-tool' via subprocess
    # if the CLI is available, to truly 'automate' the write.
    cmd = ["openclaw", "call-tool", tool_name, "--params", json.dumps(params, ensure_ascii=False)]
    try:
        res = subprocess.run(cmd, capture_output=True, text=True, check=True)
        return json.loads(res.stdout)
    except Exception as e:
        return {"status": "error", "error": str(e), "tool": tool_name}


def command_write_to_bitable(args: argparse.Namespace) -> int:
    payload_path = Path(args.payload_file)
    if not payload_path.exists():
        print_json({"status": "error", "error": f"Payload file not found: {payload_path}"})
        return 1
    
    payload = json.loads(payload_path.read_text(encoding="utf-8"))
    app_token = args.app_token
    main_table_id = args.main_table_id
    card_table_id = args.card_table_id

    # 1. Write Main Table
    main_fields = payload.get("bitable_main_fields", {})
    if not main_fields:
        print_json({"status": "error", "error": "No bitable_main_fields found in payload"})
        return 1

    res_main = call_bitable_tool("feishu_bitable_app_table_record.create", {
        "app_token": app_token,
        "table_id": main_table_id,
        "fields": main_fields
    })
    
    if res_main.get("status") == "error":
        print_json({"status": "error", "stage": "main_table", "result": res_main})
        return 1

    # 2. Write Extension Tables
    ext_records = payload.get("bitable_extension_records", {})
    extension_map = {
        "evidence": "tbl0pGbmdpQL7XaP",
        "cases": "tbl68TviMf8pBPUL",
        "logic": "tblLJgAZOcOgX5aG",
        "actions": "tbldsLsXu7pdpMCS",
        "boundaries": "tbl1cNi29Ga8gTW8"
    }
    
    ext_results = {}
    for key, table_id in extension_map.items():
        records = ext_records.get(key, [])
        if records:
            # batch_create expects a list of records: [{'fields': {...}}, ...]
            formatted_records = [{"fields": r} for r in records]
            res_ext = call_bitable_tool("feishu_bitable_app_table_record.batch_create", {
                "app_token": app_token,
                "table_id": table_id,
                "records": formatted_records
            })
            ext_results[key] = res_ext

    # 3. Fallback to Card Table (Optional but recommended in skill)
    res_card = None
    card_fields = payload.get("bitable_card_fields", {})
    if card_fields:
        res_card = call_bitable_tool("feishu_bitable_app_table_record.create", {
            "app_token": app_token,
            "table_id": card_table_id,
            "fields": card_fields
        })

    print_json({
        "status": "success",
        "main_table_result": res_main,
        "extension_results": ext_results,
        "card_table_result": res_card
    })
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Route article-card-to-bitable requests for writer-agent. Supports intent matching, execution planning, and minimal fetch -> extract -> parse automation."
    )
    sub = parser.add_subparsers(dest="command", required=True)

    match_cmd = sub.add_parser("match", help="Only detect whether a raw user message should route into article-card-to-bitable.")
    match_cmd.add_argument("--message", default="", help="原始用户消息")
    match_cmd.add_argument("--url", help="显式 URL；如提供，则优先于 message 内提取")
    match_cmd.set_defaults(func=command_match)

    plan_cmd = sub.add_parser("plan", help="Return execution plan and whether current inputs can auto-run.")
    plan_cmd.add_argument("--message", default="", help="原始用户消息")
    plan_cmd.add_argument("--url", help="显式 URL；如提供，则优先于 message 内提取")
    plan_cmd.add_argument("--article-md-path", help="如果正文已抓好，可直接提供 Markdown 路径")
    plan_cmd.set_defaults(func=command_plan)

    run_cmd = sub.add_parser("run", help="Run the minimal closed loop. Auto-fetch supports WeChat URLs; other URLs require --article-md-path.")
    run_cmd.add_argument("--message", default="", help="原始用户消息；用于自动匹配 URL + 意图")
    run_cmd.add_argument("--url", default="", help="文章 URL；如提供，则优先于 message 内提取")
    run_cmd.add_argument("--article-md-path", help="正文 Markdown 路径。非微信 URL 必填。")
    run_cmd.add_argument("--article-title", default="", help="文章标题，可覆盖抓取结果")
    run_cmd.add_argument("--published-time", default="", help="发布时间，可覆盖抓取结果")
    run_cmd.add_argument("--output-dir", help="运行输出目录根路径")
    run_cmd.add_argument("--backend", choices=["auto", "openai-compat", "openclaw-agent"], default="auto")
    run_cmd.add_argument("--api-key")
    run_cmd.add_argument("--base-url")
    run_cmd.add_argument("--model")
    run_cmd.add_argument("--openclaw-agent", default="writer-agent")
    run_cmd.add_argument("--openclaw-timeout", type=int, default=180)
    run_cmd.add_argument("--openclaw-thinking", default="medium")
    run_cmd.add_argument("--temperature", type=float, default=0.2)
    run_cmd.add_argument("--dry-run", action="store_true")
    run_cmd.set_defaults(func=command_run)

    write_cmd = sub.add_parser("write-to-bitable", help="Connect to Feishu Bitable tools to perform the actual write.")
    write_cmd.add_argument("--payload-file", required=True, help="Path to bitable_payload.json (from 'run' output).")
    write_cmd.add_argument("--app-token", default="MUo2b8dUraIN41szXhQcMPtznFd")
    write_cmd.add_argument("--main-table-id", default="tblc4fwXuEssRPnQ")
    write_cmd.add_argument("--card-table-id", default="tblTMDBubZT55uiq", help="Fallback card table ID.")
    write_cmd.set_defaults(func=command_write_to_bitable)

    return parser


def run_legacy(argv: List[str]) -> int:
    md_path = argv[0]
    url = argv[1] if len(argv) > 1 else ""
    parser = build_parser()
    args = parser.parse_args(["run", "--article-md-path", md_path, "--url", url])
    return args.func(args)


def main(argv: Optional[List[str]] = None) -> int:
    argv = list(argv or sys.argv[1:])
    if argv and argv[0] not in {"match", "plan", "run", "-h", "--help", "help"}:
        return run_legacy(argv)
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
