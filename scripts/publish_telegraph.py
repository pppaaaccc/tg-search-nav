#!/usr/bin/env python3
"""Publish or update a Google-indexable Telegraph (telegra.ph) guide pointing to your Cloudflare Pages site.

Zero third-party dependencies (standard library only). Works on Windows and Linux.
Usage:
  python scripts/publish_telegraph.py --site-url https://your-project.pages.dev --dry-run
  python scripts/publish_telegraph.py --site-url https://your-project.pages.dev
"""

import argparse
import json
import pathlib
import sys
import urllib.error
import urllib.parse
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
TOOLS_PATH = ROOT / "public" / "data" / "tools.json"
TOKEN_PATH = ROOT / ".telegraph_token.json"


def api_call(method: str, payload: dict) -> dict:
    url = f"https://api.telegra.ph/{method}"
    data = urllib.parse.urlencode(payload).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=data,
        headers={"User-Agent": "tg-search-nav-publisher/1.0"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            body = json.loads(resp.read().decode("utf-8"))
    except urllib.error.URLError as exc:
        raise RuntimeError(f"Network error calling Telegraph API ({method}): {exc}") from exc

    if not body.get("ok"):
        raise RuntimeError(f"Telegraph API error ({method}): {body}")
    return body["result"]


def load_or_create_token(short_name: str, author_name: str, site_url: str) -> dict:
    if TOKEN_PATH.exists():
        return json.loads(TOKEN_PATH.read_text(encoding="utf-8"))

    result = api_call(
        "createAccount",
        {
            "short_name": short_name,
            "author_name": author_name,
            "author_url": site_url,
        },
    )
    TOKEN_PATH.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    return result


def build_content(site_url: str, tools_data: dict) -> list:
    site_url = site_url.rstrip("/")
    updated = tools_data.get("site", {}).get("lastUpdated", "")
    tools = tools_data.get("tools", [])

    nodes = [
        {
            "tag": "p",
            "children": [
                "吉搜停服后，很多 Telegram 用户找不到稳定的搜群、搜频道与资源检索机器人。本文整理了目前实测可用的替代入口，所有链接均通过统一中转页维护，避免后续机器人换号失效。"
            ],
        },
        {
            "tag": "p",
            "children": [
                {"tag": "strong", "children": ["实时状态导航页（建议收藏）："]},
                {"tag": "a", "attrs": {"href": f"{site_url}/?src=telegraph"}, "children": [site_url]},
            ],
        },
        {"tag": "h3", "children": ["一、当前可用 Telegram 搜索机器人替代入口"]},
    ]

    for tool in tools:
        if tool.get("status") == "down":
            continue
        slug = tool["slug"]
        go_url = f"{site_url}/go/{slug}?src=telegraph"
        nodes.append(
            {
                "tag": "h4",
                "children": [f"{tool['name']}（{tool.get('statusText', '可用')}）"],
            }
        )
        nodes.append({"tag": "p", "children": [tool.get("summary", "")]})
        nodes.append(
            {
                "tag": "p",
                "children": [
                    "直达入口：",
                    {"tag": "a", "attrs": {"href": go_url}, "children": [go_url]},
                ],
            }
        )

    nodes.extend(
        [
            {"tag": "h3", "children": ["二、使用建议与防失联说明"]},
            {
                "tag": "ul",
                "children": [
                    {"tag": "li", "children": ["建议同时保留 1 个主力搜索 + 1 个备用搜索，遇到限流或冷门词时交叉检索。"]},
                    {"tag": "li", "children": ["切勿轻信私信推销或冒充吉搜官方的克隆机器人，不要在搜索 Bot 中输入验证码或钱包私钥。"]},
                    {"tag": "li", "children": ["如发现链接失效，请直接访问上方导航页获取最新同步后的可用入口。"]},
                ],
            },
            {
                "tag": "p",
                "children": [f"最近核验日期：{updated}。"],
            },
        ]
    )
    return nodes


def main() -> int:
    parser = argparse.ArgumentParser(description="Publish guide page to telegra.ph")
    parser.add_argument("--site-url", required=True, help="Your deployed Cloudflare Pages URL, e.g. https://xxx.pages.dev")
    parser.add_argument("--title", default="吉搜挂了怎么办？2026 Telegram 搜索机器人可用替代清单（持续更新）")
    parser.add_argument("--author", default="TG Search Status")
    parser.add_argument("--dry-run", action="store_true", help="Print generated content without calling Telegraph API")
    args = parser.parse_args()

    if not TOOLS_PATH.exists():
        print(f"Error: {TOOLS_PATH} not found.", file=sys.stderr)
        return 1

    tools_data = json.loads(TOOLS_PATH.read_text(encoding="utf-8"))
    nodes = build_content(args.site_url, tools_data)

    if args.dry_run:
        print(json.dumps({"title": args.title, "author": args.author, "content": nodes}, ensure_ascii=False, indent=2))
        return 0

    account = load_or_create_token("tgnav", args.author, args.site_url)
    page = api_call(
        "createPage",
        {
            "access_token": account["access_token"],
            "title": args.title,
            "author_name": args.author,
            "author_url": args.site_url,
            "content": json.dumps(nodes, ensure_ascii=False),
            "return_content": "false",
        },
    )
    print("Published successfully!")
    print("Telegraph URL:", page["url"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
