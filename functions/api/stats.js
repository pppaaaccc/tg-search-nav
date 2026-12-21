import toolsData from "../../public/data/tools.json";

export async function onRequestGet(context) {
  const { request, env } = context;
  const url = new URL(request.url);
  const requiredToken = env?.STATS_TOKEN;

  if (!requiredToken) {
    return Response.json(
      {
        ok: false,
        message: "STATS_TOKEN is not configured in Cloudflare Pages environment variables.",
      },
      { status: 503 }
    );
  }

  const provided = url.searchParams.get("token") || request.headers.get("x-stats-token") || "";
  if (provided !== requiredToken) {
    return Response.json({ ok: false, message: "Unauthorized" }, { status: 401 });
  }

  if (!env.CLICK_STATS) {
    return Response.json({
      ok: true,
      note: "KV namespace CLICK_STATS is not bound yet. Bind CLICK_STATS in Cloudflare Pages Settings > Functions to persist counts.",
      counts: {},
    });
  }

  const tools = Array.isArray(toolsData.tools) ? toolsData.tools : [];
  const counts = {};

  for (const tool of tools) {
    const slug = tool.slug;
    const total = parseInt((await env.CLICK_STATS.get(`clicks:total:${slug}`)) || "0", 10) || 0;
    const sources = {};
    for (const src of ["site", "telegraph", "github", "x", "tg", "direct"]) {
      const val = parseInt((await env.CLICK_STATS.get(`clicks:src:${slug}:${src}`)) || "0", 10) || 0;
      if (val > 0) sources[src] = val;
    }
    counts[slug] = { total, sources };
  }

  return Response.json(
    { ok: true, updatedAt: new Date().toISOString(), counts },
    { headers: { "Cache-Control": "no-store" } }
  );
}
