import toolsData from "../../public/data/tools.json";

function isUnconfigured(url) {
  return !url || typeof url !== "string" || url.includes("REPLACE_WITH_YOUR_");
}

async function recordClick(env, slug, src) {
  if (!env || !env.CLICK_STATS) return;
  try {
    const safeSrc = (src || "direct").replace(/[^a-zA-Z0-9_-]/g, "").slice(0, 32) || "direct";
    const totalKey = `clicks:total:${slug}`;
    const srcKey = `clicks:src:${slug}:${safeSrc}`;

    const [totalRaw, srcRaw] = await Promise.all([
      env.CLICK_STATS.get(totalKey),
      env.CLICK_STATS.get(srcKey),
    ]);

    const nextTotal = (parseInt(totalRaw || "0", 10) || 0) + 1;
    const nextSrc = (parseInt(srcRaw || "0", 10) || 0) + 1;

    await Promise.all([
      env.CLICK_STATS.put(totalKey, String(nextTotal)),
      env.CLICK_STATS.put(srcKey, String(nextSrc)),
    ]);
  } catch (err) {
    console.error("KV click log failed:", err);
  }
}

export async function onRequestGet(context) {
  const { request, params, env, waitUntil } = context;
  const slug = String(params.slug || "").trim().toLowerCase();
  const url = new URL(request.url);
  const src = url.searchParams.get("src") || "direct";

  const tools = Array.isArray(toolsData.tools) ? toolsData.tools : [];
  const tool = tools.find((item) => String(item.slug || "").toLowerCase() === slug);

  if (!tool || tool.status === "down") {
    return Response.redirect(new URL("/?notice=unavailable", url.origin).toString(), 302);
  }

  if (isUnconfigured(tool.targetUrl)) {
    return Response.redirect(new URL("/?notice=unconfigured", url.origin).toString(), 302);
  }

  const logPayload = {
    event: "affiliate_redirect",
    slug,
    src,
    country: request.cf?.country || "unknown",
    referer: request.headers.get("referer") || "",
    ts: new Date().toISOString(),
  };
  console.log(JSON.stringify(logPayload));

  if (typeof waitUntil === "function") {
    waitUntil(recordClick(env, slug, src));
  }

  return new Response(null, {
    status: 302,
    headers: {
      Location: tool.targetUrl,
      "Cache-Control": "no-store, no-cache, must-revalidate",
      "X-Robots-Tag": "noindex, nofollow",
    },
  });
}
