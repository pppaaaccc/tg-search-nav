#!/usr/bin/env python3
"""Static SEO article generator + sitemap updater for tg-search-nav.
Zero third-party dependencies. Runs on loft-linux (manually or via weekly cron).
"""

import argparse
import datetime
import html
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
CONTENT_PATH = ROOT / "content" / "articles.json"
PUBLIC_DIR = ROOT / "public"
ARTICLES_DIR = PUBLIC_DIR / "articles"
INDEX_JSON_PATH = PUBLIC_DIR / "data" / "articles-index.json"
SITEMAP_PATH = PUBLIC_DIR / "sitemap.xml"
TOOLS_PATH = PUBLIC_DIR / "data" / "tools.json"


def render_article_html(article: dict, base_url: str) -> str:
    title = html.escape(article["title"])
    desc = html.escape(article["description"])
    keywords = html.escape(article.get("keywords", "Telegram搜索机器人,吉搜替代,快搜,TG搜群"))
    date = html.escape(article["publishedAt"])
    slug = article["slug"]
    canonical = f"{base_url}/articles/{slug}.html"

    sections_html = []
    for sec in article.get("sections", []):
        h2 = html.escape(sec["heading"])
        paras = "\n".join(f"      <p>{html.escape(p)}</p>" for p in sec.get("paragraphs", []))
        bullets = ""
        if sec.get("bullets"):
            items = "\n".join(f"        <li>{html.escape(b)}</li>" for b in sec["bullets"])
            bullets = f"\n      <ul>\n{items}\n      </ul>"
        sections_html.append(f"    <section class=\"article-section\">\n      <h2>{h2}</h2>\n{paras}{bullets}\n    </section>")

    body_html = "\n".join(sections_html)
    return f"""<!DOCTYPE html>
<html lang="zh-Hans">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{title} | TG 搜索工具状态导航</title>
  <meta name="description" content="{desc}" />
  <meta name="keywords" content="{keywords}" />
  <link rel="canonical" href="{canonical}" />
  <meta property="og:type" content="article" />
  <meta property="og:title" content="{title}" />
  <meta property="og:description" content="{desc}" />
  <link rel="stylesheet" href="/styles.css" />
  <style>
    .article-wrap {{ max-width: 780px; margin: 36px auto 56px; }}
    .article-meta {{ color: var(--text-muted); font-size: 0.9rem; margin-bottom: 24px; }}
    .article-section {{ margin-bottom: 26px; }}
    .article-section h2 {{ font-size: 1.25rem; margin: 0 0 10px; }}
    .article-section p, .article-section li {{ color: #cbd5e1; }}
    .cta-box {{
      background: var(--bg-card);
      border: 1px solid rgba(56, 189, 248, 0.35);
      border-radius: 14px;
      padding: 20px;
      margin: 28px 0;
    }}
    .cta-links {{ display: flex; gap: 12px; flex-wrap: wrap; margin-top: 14px; }}
    .cta-links a {{ width: auto; padding: 10px 16px; }}
  </style>
</head>
<body>
  <header class="topbar">
    <div class="container topbar-inner">
      <a class="brand" href="/">
        <span class="brand-dot" aria-hidden="true"></span>
        <span>TG 搜索工具状态导航</span>
      </a>
      <nav class="nav-actions">
        <a class="nav-link" href="/">返回首页</a>
        <a class="nav-link" href="/articles/">全部文章</a>
      </nav>
    </div>
  </header>

  <main class="container">
    <article class="article-wrap">
      <h1>{title}</h1>
      <div class="article-meta">发布/更新日期：{date} · 分类：Telegram 搜索指南</div>
      <p>{desc}</p>

      <div class="cta-box">
        <strong>快速直达当前可用 TG 搜索机器人（防失联中转）：</strong>
        <div class="cta-links">
          <a class="btn btn-primary" href="/go/kuaisou?src=article" target="_blank" rel="noopener noreferrer nofollow">打开快搜 (主力)</a>
          <a class="btn btn-secondary" href="/go/super?src=article" target="_blank" rel="noopener noreferrer nofollow">打开 Super 超级搜索</a>
          <a class="btn btn-secondary" href="/go/jiso?src=article" target="_blank" rel="noopener noreferrer nofollow">打开极搜/吉搜入口</a>
        </div>
      </div>

{body_html}

      <div class="cta-box">
        <strong>想查看全部机器人实时状态与横向对比？</strong>
        <div class="cta-links">
          <a class="btn btn-primary" href="/">查看完整状态导航页 →</a>
        </div>
      </div>
    </article>
  </main>

  <footer>
    <div class="container footer-inner">
      <span>免责声明：本页仅提供公开 Telegram 检索工具的使用指南与中转导航，不托管任何第三方内容。</span>
      <span><a href="/">首页</a> · <a href="/articles/">文章归档</a></span>
    </div>
  </footer>
</body>
</html>
"""


def render_archive_html(published: list, base_url: str) -> str:
    items_html = []
    for a in published:
        items_html.append(
            f"""      <article class="card">
        <div>
          <div class="card-header">
            <h2 class="card-title" style="font-size:1.1rem"><a href="/articles/{a['slug']}.html">{html.escape(a['title'])}</a></h2>
          </div>
          <p class="card-summary">{html.escape(a['description'])}</p>
        </div>
        <div style="font-size:0.85rem;color:var(--text-muted)">更新于 {html.escape(a['publishedAt'])} · <a href="/articles/{a['slug']}.html">阅读全文 →</a></div>
      </article>"""
        )

    return f"""<!DOCTYPE html>
<html lang="zh-Hans">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Telegram 搜索指南与评测文章归档 | TG 搜索工具状态导航</title>
  <meta name="description" content="整理吉搜替代方案、快搜与 Super 使用技巧、TG 搜群防骗与防失联指南，持续更新。" />
  <link rel="canonical" href="{base_url}/articles/" />
  <link rel="stylesheet" href="/styles.css" />
</head>
<body>
  <header class="topbar">
    <div class="container topbar-inner">
      <a class="brand" href="/">
        <span class="brand-dot" aria-hidden="true"></span>
        <span>TG 搜索工具状态导航</span>
      </a>
      <nav class="nav-actions">
        <a class="nav-link" href="/">返回首页</a>
      </nav>
    </div>
  </header>
  <main class="container">
    <section class="hero">
      <div class="hero-tag">持续更新 · 长尾指南</div>
      <h1>Telegram 搜索机器人使用教程与实测文章</h1>
      <p>围绕吉搜替代、搜群技巧、频道发现与防骗安全整理的实用攻略，所有入口均走防失联中转。</p>
    </section>
    <section class="section">
      <div class="cards-grid">
{chr(10).join(items_html)}
      </div>
    </section>
  </main>
  <footer>
    <div class="container footer-inner">
      <span>TG 搜索工具状态导航</span>
      <span><a href="/">返回首页</a></span>
    </div>
  </footer>
</body>
</html>
"""


def write_sitemap(published: list, base_url: str, today: str) -> None:
    urls = [
        f"  <url>\n    <loc>{base_url}/</loc>\n    <lastmod>{today}</lastmod>\n    <changefreq>weekly</changefreq>\n    <priority>1.0</priority>\n  </url>",
        f"  <url>\n    <loc>{base_url}/articles/</loc>\n    <lastmod>{today}</lastmod>\n    <changefreq>weekly</changefreq>\n    <priority>0.8</priority>\n  </url>",
    ]
    for a in published:
        urls.append(
            f"  <url>\n    <loc>{base_url}/articles/{a['slug']}.html</loc>\n    <lastmod>{a['publishedAt']}</lastmod>\n    <changefreq>monthly</changefreq>\n    <priority>0.7</priority>\n  </url>"
        )
    xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "\n".join(urls) + "\n</urlset>\n"
    SITEMAP_PATH.write_text(xml, encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--publish-next", action="store_true", help="Promote the next queued article to published")
    args = parser.parse_args()

    today = datetime.date.today().isoformat()
    tools_data = json.loads(TOOLS_PATH.read_text(encoding="utf-8"))
    base_url = tools_data.get("site", {}).get("baseUrl", "https://tg-search-nav.pages.dev").rstrip("/")
    articles = json.loads(CONTENT_PATH.read_text(encoding="utf-8"))

    if args.publish_next:
        for a in articles:
            if a.get("status") == "queued":
                a["status"] = "published"
                a["publishedAt"] = today
                print(f"Promoted queued article: {a['slug']}")
                break
        CONTENT_PATH.write_text(json.dumps(articles, ensure_ascii=False, indent=2), encoding="utf-8")

    published = [a for a in articles if a.get("status") == "published"]
    published.sort(key=lambda x: x.get("publishedAt", ""), reverse=True)

    ARTICLES_DIR.mkdir(parents=True, exist_ok=True)
    for a in published:
        out_path = ARTICLES_DIR / f"{a['slug']}.html"
        out_path.write_text(render_article_html(a, base_url), encoding="utf-8")

    (ARTICLES_DIR / "index.html").write_text(render_archive_html(published, base_url), encoding="utf-8")

    index_payload = [
        {"slug": a["slug"], "title": a["title"], "description": a["description"], "publishedAt": a["publishedAt"]}
        for a in published
    ]
    INDEX_JSON_PATH.write_text(json.dumps(index_payload, ensure_ascii=False, indent=2), encoding="utf-8")
    write_sitemap(published, base_url, today)

    # Keep site lastUpdated fresh
    tools_data["site"]["lastUpdated"] = today
    TOOLS_PATH.write_text(json.dumps(tools_data, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"Built {len(published)} published articles and updated sitemap.xml ({today}).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
