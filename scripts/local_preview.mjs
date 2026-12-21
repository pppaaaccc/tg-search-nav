import fs from "node:fs";
import http from "node:http";
import path from "node:path";
import { fileURLToPath } from "node:url";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(__dirname, "..");
const PUBLIC_DIR = path.join(ROOT, "public");
const TOOLS_PATH = path.join(PUBLIC_DIR, "data", "tools.json");
const PORT = Number(process.env.PORT || 18788);

const MIME = {
  ".html": "text/html; charset=utf-8",
  ".css": "text/css; charset=utf-8",
  ".js": "application/javascript; charset=utf-8",
  ".json": "application/json; charset=utf-8",
  ".txt": "text/plain; charset=utf-8",
  ".xml": "application/xml; charset=utf-8",
  ".svg": "image/svg+xml",
  ".png": "image/png",
  ".ico": "image/x-icon",
};

function handleGoRedirect(req, res, url) {
  const slug = decodeURIComponent(url.pathname.replace(/^\/go\//, "")).trim().toLowerCase();
  const src = url.searchParams.get("src") || "direct";
  const toolsData = JSON.parse(fs.readFileSync(TOOLS_PATH, "utf-8"));
  const tool = (toolsData.tools || []).find((t) => String(t.slug || "").toLowerCase() === slug);

  if (!tool || tool.status === "down") {
    res.writeHead(302, { Location: "/?notice=unavailable", "Cache-Control": "no-store" });
    res.end();
    return;
  }

  if (!tool.targetUrl || tool.targetUrl.includes("REPLACE_WITH_YOUR_")) {
    res.writeHead(302, { Location: "/?notice=unconfigured", "Cache-Control": "no-store" });
    res.end();
    return;
  }

  console.log(JSON.stringify({ event: "local_affiliate_redirect", slug, src, target: tool.targetUrl }));
  res.writeHead(302, {
    Location: tool.targetUrl,
    "Cache-Control": "no-store",
    "X-Robots-Tag": "noindex, nofollow",
  });
  res.end();
}

const server = http.createServer((req, res) => {
  const url = new URL(req.url || "/", `http://127.0.0.1:${PORT}`);

  if (url.pathname.startsWith("/go/")) {
    return handleGoRedirect(req, res, url);
  }

  let relPath = url.pathname === "/" ? "/index.html" : url.pathname;
  const safePath = path.normalize(relPath).replace(/^(\.\.[/\\])+/, "");
  const fullPath = path.join(PUBLIC_DIR, safePath);

  if (!fullPath.startsWith(PUBLIC_DIR) || !fs.existsSync(fullPath) || fs.statSync(fullPath).isDirectory()) {
    res.writeHead(404, { "Content-Type": "text/plain; charset=utf-8" });
    res.end("Not Found");
    return;
  }

  const ext = path.extname(fullPath).toLowerCase();
  res.writeHead(200, { "Content-Type": MIME[ext] || "application/octet-stream", "Cache-Control": "no-store" });
  fs.createReadStream(fullPath).pipe(res);
});

server.listen(PORT, "127.0.0.1", () => {
  console.log(`Local preview running at http://127.0.0.1:${PORT}`);
});
