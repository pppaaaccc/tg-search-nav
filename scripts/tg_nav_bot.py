#!/usr/bin/env python3
"""Zero-dependency Telegram Navigation Bot for tg-search-nav.
Reads public/data/tools.json dynamically and serves inline buttons pointing to /go/<slug>?src=tg.
Runs 24/7 on loft-linux via long polling.
"""

import json
import os
import pathlib
import sys
import time
import urllib.error
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
TOOLS_PATH = ROOT / "public" / "data" / "tools.json"
TOKEN = os.environ.get("TG_BOT_TOKEN", "").strip()

if not TOKEN:
    print("ERROR: TG_BOT_TOKEN environment variable is required.", file=sys.stderr)
    sys.exit(1)

API_BASE = f"https://api.telegram.org/bot{TOKEN}"


def tg_call(method: str, payload: dict | None = None, timeout: int = 35) -> dict:
    url = f"{API_BASE}/{method}"
    data = json.dumps(payload or {}).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def load_tools() -> tuple[str, str, list]:
    data = json.loads(TOOLS_PATH.read_text(encoding="utf-8"))
    site = data.get("site", {})
    base_url = site.get("baseUrl", "https://tg-search-nav.pages.dev").rstrip("/")
    updated = site.get("lastUpdated", "")
    tools = data.get("tools", [])
    return base_url, updated, tools


def build_keyboard(base_url: str, tools: list) -> dict:
    rows = []
    icons = {"kuaisou": "🔍", "super": "⚡", "jiso": "🧭"}
    for t in tools:
        if t.get("status") == "down":
            continue
        slug = t["slug"]
        icon = icons.get(slug, "🔎")
        badge = f" ({t['badge']})" if t.get("badge") else ""
        rows.append([
            {
                "text": f"{icon} {t['name']}{badge}",
                "url": f"{base_url}/go/{slug}?src=tg",
            }
        ])
    rows.append([
        {"text": "🌐 完整状态导航页", "url": f"{base_url}/?src=tg"},
        {"text": "📖 搜群与防骗教程", "url": f"{base_url}/articles/"},
    ])
    return {"inline_keyboard": rows}


def handle_message(msg: dict) -> None:
    chat = msg.get("chat") or {}
    chat_id = chat.get("id")
    if not chat_id:
        return

    text = (msg.get("text") or "").strip()
    lower = text.lower()
    base_url, updated, tools = load_tools()
    keyboard = build_keyboard(base_url, tools)

    if lower.startswith("/status"):
        lines = [f"📡 *当前 TG 搜索机器人可用状态*（核验日期：{updated}）\n"]
        for t in tools:
            dot = "🟢" if t.get("status") == "online" else ("🟡" if t.get("status") == "backup" else "🔴")
            lines.append(f"{dot} *{t['name']}* — {t.get('statusText', '')}\n   范围：{t.get('coverage', '')}")
        lines.append("\n点击下方按钮直接跳转（统一防失联中转）：")
        reply = "\n".join(lines)
    elif lower.startswith("/tips"):
        reply = (
            "🛡️ *Telegram 搜群技巧与防骗提示*\n\n"
            "1️⃣ *精准搜群*：用「领域 + 场景」双词组合，搜完第一时间点底部「群组/频道」分类标签过滤广告。\n"
            "2️⃣ *双引擎互补*：快搜没搜到时，用 Super 超级搜索交叉检索，往往能找到更多冷门频道和实用 Bot。\n"
            "3️⃣ *防盗号底线*：正规搜索机器人绝不会要你的登录验证码、两步验证密码或钱包私钥。\n\n"
            "👇 点击下方按钮直接使用已核验入口："
        )
    else:
        reply = (
            "👋 *欢迎使用 TG 搜索防失联导航*\n\n"
            "吉搜失效后找不到靠谱的中文搜群/搜频道工具？\n"
            "下方已为你整理当前实测可用的主力与备用搜索机器人，所有入口均走防失联中转，换号自动同步：\n\n"
            "• 发送 /status 查看各引擎最新可用状态\n"
            "• 发送 /tips 查看精准搜群与防骗指南\n\n"
            "👇 直接点击下方按钮开始搜索："
        )

    tg_call(
        "sendMessage",
        {
            "chat_id": chat_id,
            "text": reply,
            "parse_mode": "Markdown",
            "disable_web_page_preview": True,
            "reply_markup": keyboard,
        },
        timeout=15,
    )


def main() -> None:
    me = tg_call("getMe", timeout=15)
    username = (me.get("result") or {}).get("username", "unknown")
    print(f"[tg_nav_bot] Started successfully as @{username}", flush=True)

    try:
        tg_call(
            "setMyCommands",
            {
                "commands": [
                    {"command": "start", "description": "打开可用 TG 搜索机器人导航菜单"},
                    {"command": "status", "description": "查看各搜索机器人当前可用状态"},
                    {"command": "tips", "description": "搜群过滤广告与防骗指南"},
                ]
            },
            timeout=15,
        )
    except Exception as exc:
        print(f"[tg_nav_bot] setMyCommands warning: {exc}", flush=True)

    offset = 0
    while True:
        try:
            res = tg_call(
                "getUpdates",
                {"offset": offset, "timeout": 25, "allowed_updates": ["message"]},
                timeout=35,
            )
            for upd in res.get("result", []):
                offset = upd["update_id"] + 1
                msg = upd.get("message")
                if msg:
                    try:
                        handle_message(msg)
                    except Exception as exc:
                        print(f"[tg_nav_bot] handle_message error: {exc}", flush=True)
        except urllib.error.URLError as exc:
            print(f"[tg_nav_bot] network retry: {exc}", flush=True)
            time.sleep(5)
        except Exception as exc:
            print(f"[tg_nav_bot] poll error: {exc}", flush=True)
            time.sleep(5)


if __name__ == "__main__":
    main()
