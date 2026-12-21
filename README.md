# TG 搜索机器人状态导航 & 中转短链系统（零成本出海版）

这是一个专为海外流量设计的**静态 SEO 导航站 + Cloudflare Pages 动态中转短链**项目，零服务器成本、不碰国内任何社交媒体，适合长期承接 Google / Bing / Telegraph / GitHub 的被动搜索流量。

## 目录结构

```text
tg-search-nav/
├── public/
│   ├── index.html          # SEO 导航主页（内置 FAQ 结构化数据 + 简/繁切换）
│   ├── styles.css          # 响应式样式
│   ├── app.js              # 前端渲染与简/繁切换逻辑
│   ├── robots.txt          # 搜索引擎抓取配置（屏蔽 /go/ 中转被收录）
│   ├── sitemap.xml         # 站点地图（部署后替换成你的域名）
│   └── data/
│       └── tools.json      # 【核心配置文件】在这里填你的真实推广链接
├── functions/
│   ├── go/[slug].js        # Cloudflare Pages Functions：302 中转跳转 + 渠道统计
│   └── api/stats.js        # （可选）绑定 Cloudflare KV 后查看各渠道点击统计
└── scripts/
    ├── local_preview.mjs   # 本地预览与跳转测试脚本
    └── publish_telegraph.py# 一键发布文章到 Telegraph (telegra.ph)
```

---

## 第一步：填入你的真实推广链接（唯一需要改的文件）

打开 `public/data/tools.json`，把里面的 `targetUrl` 替换成你的真实推广链接（例如快搜、以及其他你手里有的 TG 搜索机器人链接）：

- 修改 `kuaisou` 的 `targetUrl`
- 把 `search-alt-1`、`search-alt-2` 改成你手里的其他搜索机器人名称、介绍与推广链接（如果暂时只有一个，可以把多余的条目删掉）
- 以后如果某个机器人挂了或换新链接，**只需要改 `tools.json` 里的 `targetUrl` 并推送到 GitHub**，全网发出去的 `/go/kuaisou` 短链会自动秒切到新目标！

---

## 第二步：3 分钟免费部署到 GitHub + Cloudflare Pages

1. **推送到 GitHub**：
   - 在 GitHub 新建一个公开仓库（例如 `tg-search-nav`，公开仓库本身还能吃 GitHub 的 Google 权重）。
   - 在本目录执行：
     ```bash
     git init
     git add .
     git commit -m "Initial TG search navigation site"
     git branch -M main
     git remote add origin https://github.com/你的用户名/tg-search-nav.git
     git push -u origin main
     ```
2. **连接 Cloudflare Pages（免费）**：
   - 登录 Cloudflare 控制台 → 左侧 **Workers & Pages** → **Create** → **Pages** → **Connect to Git**。
   - 选中你的 `tg-search-nav` 仓库。
   - **构建配置**：
     - Framework preset：`None`
     - Build command：留空
     - Build output directory：`public`
   - 点击 **Save and Deploy**。1 分钟后你会拿到一个免费域名，例如：`https://tg-search-nav.pages.dev`。
3. **更新站点地图域名**：
   - 把 `public/data/tools.json`、`public/robots.txt`、`public/sitemap.xml` 里的 `https://your-project.pages.dev` 换成你实际拿到的 `https://xxx.pages.dev`，重新 `git push` 一次即可。
4. **（可选）开启点击次数统计**：
   - 在 Cloudflare 控制台 → **Storage & Databases** → **KV** 创建一个命名空间（例如 `tg_nav_clicks`）。
   - 回到你的 Pages 项目 → **Settings** → **Bindings** → 添加 KV Namespace，Variable name 填 `CLICK_STATS`。
   - 在 **Environment variables** 添加 `STATS_TOKEN`（随便设一个强密码）。
   - 以后访问 `https://你的域名/api/stats?token=你的密码` 就能看到每个按钮、每个渠道（`site`、`telegraph`、`github` 等）带来了多少次点击。

---

## 第三步：获取被动流量（完全不碰国内社媒）

1. **提交给 Google 与 Bing（最重要）**：
   - 打开 [Google Search Console](https://search.google.com/search-console) 和 [Bing Webmaster Tools](https://www.bing.com/webmasters)，添加你的 `pages.dev` 网址并提交 `sitemap.xml`。
2. **一键发布 Telegraph（`telegra.ph`）文章**：
   - 部署好后，在本地或你的 Linux 机器上运行：
     ```bash
     python scripts/publish_telegraph.py --site-url https://你的域名.pages.dev
     ```
   - 脚本会自动生成一篇带中转短链（`?src=telegraph`）的攻略文章并返回 `https://telegra.ph/...` 链接，Google 收录极快。
3. **GitHub 仓库 README 引流**：
   - 把你的 GitHub 仓库描述写清楚（如 `2026 Telegram Search Bots Status & Alternatives (JiSou / KuaiSou)`），在仓库首页放上你的导航站链接（`?src=github`）。

---

## 新手速查：互联网返佣（Affiliate）的核心逻辑

既然你刚接触互联网返佣，记住这 4 条最值钱的底层逻辑，能帮你少走 90% 的弯路：

1. **返佣的 3 种常见结算方式**：
   - **CPA（按有效拉新付费）**：用户通过你的链接注册/启动机器人并完成基础活跃，给你固定一笔钱（很多 TG 搜索机器人就是类似模式）。
   - **CPS（按成交分成）**：用户通过你的链接买单（比如海外 VPS、域名、VPN/机场、SaaS 工具），你拿 15%~50% 佣金。
   - **RevShare（持续分成 / 管道收益）**：只要你拉来的用户后续一直充值/续费，你每个月都能持续拿分成（最香，属于睡后收入）。
2. **为什么一定要用 `/go/` 302 中转短链？**
   - `302` 是临时重定向，浏览器不会死记住旧地址。你今天在 Telegraph、GitHub、X 上发的是 `你的域名/go/kuaisou`，半年后就算快搜倒闭了，你把后台目标换成“新搜”，所有旧文章的流量瞬间全部复活。
3. **不要把鸡蛋放在一个机器人里**：
   - TG 搜索机器人属于高波动项目（容易封号或改规则）。你的导航站天然可以同时挂 **2~3 个搜索机器人**，甚至后续顺手挂上海外刚需工具（如海外服务器、工具类 Bot、AI 工具联盟），同一波流量可以多次变现。
4. **合规长久原则**：
   - 只做**主动搜索承接（SEO / 导航 / 评测 / 自己的频道）**，不去做群发刷屏。主动搜进来的用户意图最强、转化率最高，而且账号和站点零封禁风险。
