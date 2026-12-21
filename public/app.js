const I18N = {
  zh: {
    brand: "TG 搜索工具状态导航",
    navTools: "可用入口",
    navCompare: "横向对比",
    navFaq: "常见问题",
    langToggle: "繁體中文",
    heroTag: "实时追踪 · 防失联中转",
    heroTitle: "吉搜挂了怎么办？2026 Telegram 搜索机器人可用替代清单",
    heroDesc: "吉搜停服后，不少老用户难以找到稳定的中文搜群与搜频道工具。本页持续整理实测可用的 Telegram 搜索机器人入口，并提供防失联中转跳转，建议收藏备用。",
    metaUpdated: "最近核验：",
    metaRoute: "跳转方式：统一中转（失效自动切换）",
    secToolsTitle: "当前可用 Telegram 搜索机器人",
    secToolsDesc: "点击按钮将自动跳转到对应 Telegram 机器人；若遇原入口更换，本页中转链接将同步更新。",
    secCompareTitle: "主流 TG 搜索工具横向对比",
    secCompareDesc: "按响应速度、索引范围与当前可用性整理，方便按需求选择主搜与备用入口。",
    thName: "工具名称",
    thStatus: "当前状态",
    thSpeed: "响应速度",
    thCoverage: "索引范围",
    thAction: "入口",
    openBtn: "立即打开机器人",
    backupBtn: "打开备用入口",
    downBtn: "已停服（请用上方替代）",
    tableOpen: "前往使用",
    tableDown: "已失效",
    secTipsTitle: "使用与防坑提示",
    tip1Title: "1. 谨防假冒克隆号",
    tip1Body: "热门机器人停服后，Telegram 内常出现同名高仿号或诱导转账的钓鱼 Bot，切勿在搜索机器人中输入验证码或私钥。",
    tip2Title: "2. 主力 + 备用组合使用",
    tip2Body: "不同搜索机器人的群组抓取侧重点不同，建议收藏本页并保留 1 个主搜 + 1 个备用，冷门关键词可交叉检索。",
    tip3Title: "3. 善用筛选指令",
    tip3Body: "输入核心词后，优先点击机器人下方提供的“群组 / 频道 / 机器人”分类标签，能大幅减少广告结果干扰。",
    secFaqTitle: "常见问题 (FAQ)",
    faq1Q: "吉搜为什么打不开了？还会恢复吗？",
    faq1A: "吉搜主入口已停止响应，属于典型的服务停服或限流下线情况。与其等待恢复，建议直接迁移到本页标注“稳定可用”的替代搜索机器人。",
    faq2Q: "点击入口后为什么先经过 /go/ 跳转？",
    faq2A: "因为 TG 搜索机器人偶尔会更换新用户名或备用号。通过本页统一的 /go/ 中转链接访问，后续只需后台切换目标地址，您收藏的入口就能持续有效。",
    faq3Q: "支持手机和电脑端 Telegram 吗？",
    faq3A: "支持。点击按钮后会自动唤起本机安装的 Telegram 客户端（iOS / Android / Windows / macOS 均可），打开后点击底部的 Start 即可开始搜索。",
    footerNote: "免责声明：本页仅提供公开 Telegram 检索工具的可用性记录与跳转导航，不托管任何第三方群组内容。部分链接含推广参数，不影响您的免费使用。",
    unconfiguredNotice: "提示：当前仍有工具的跳转链接尚未配置（占位符状态）。请编辑 public/data/tools.json，将 targetUrl 替换为你的真实推广链接。"
  },
  tw: {
    brand: "TG 搜尋工具狀態導航",
    navTools: "可用入口",
    navCompare: "橫向對比",
    navFaq: "常見問題",
    langToggle: "简体中文",
    heroTag: "即時追蹤 · 防失聯中轉",
    heroTitle: "吉搜掛了怎麼辦？2026 Telegram 搜尋機器人可用替代清單",
    heroDesc: "吉搜停服後，不少老用戶難以找到穩定的中文搜群與搜頻道工具。本頁持續整理實測可用的 Telegram 搜尋機器人入口，並提供防失聯中轉跳轉，建議收藏備用。",
    metaUpdated: "最近核驗：",
    metaRoute: "跳轉方式：統一中轉（失效自動切換）",
    secToolsTitle: "當前可用 Telegram 搜尋機器人",
    secToolsDesc: "點擊按鈕將自動跳轉到對應 Telegram 機器人；若遇原入口更換，本頁中轉連結將同步更新。",
    secCompareTitle: "主流 TG 搜尋工具橫向對比",
    secCompareDesc: "按響應速度、索引範圍與當前可用性整理，方便按需求選擇主搜與備用入口。",
    thName: "工具名稱",
    thStatus: "當前狀態",
    thSpeed: "響應速度",
    thCoverage: "索引範圍",
    thAction: "入口",
    openBtn: "立即打開機器人",
    backupBtn: "打開備用入口",
    downBtn: "已停服（請用上方替代）",
    tableOpen: "前往使用",
    tableDown: "已失效",
    secTipsTitle: "使用與防坑提示",
    tip1Title: "1. 謹防假冒克隆號",
    tip1Body: "熱門機器人停服後，Telegram 內常出現同名高仿號或誘導轉帳的釣魚 Bot，切勿在搜尋機器人中輸入驗證碼或私鑰。",
    tip2Title: "2. 主力 + 備用組合使用",
    tip2Body: "不同搜尋機器人的群組抓取側重點不同，建議收藏本頁並保留 1 個主搜 + 1 個備用，冷門關鍵詞可交叉檢索。",
    tip3Title: "3. 善用篩選指令",
    tip3Body: "輸入核心詞後，優先點擊機器人下方提供的「群組 / 頻道 / 機器人」分類標籤，能大幅減少廣告結果干擾。",
    secFaqTitle: "常見問題 (FAQ)",
    faq1Q: "吉搜為什麼打不開了？還會恢復嗎？",
    faq1A: "吉搜主入口已停止響應，屬於典型的服務停服或限流下線情況。與其等待恢復，建議直接遷移到本頁標註「穩定可用」的替代搜尋機器人。",
    faq2Q: "點擊入口後為什麼先經過 /go/ 跳轉？",
    faq2A: "因為 TG 搜尋機器人偶爾會更換新用戶名或備用號。通過本頁統一的 /go/ 中轉連結訪問，後續只需後台切換目標地址，您收藏的入口就能持續有效。",
    faq3Q: "支援手機和電腦端 Telegram 嗎？",
    faq3A: "支援。點擊按鈕後會自動喚起本機安裝的 Telegram 客戶端（iOS / Android / Windows / macOS 均可），打開後點擊底部的 Start 即可開始搜尋。",
    footerNote: "免責聲明：本頁僅提供公開 Telegram 檢索工具的可用性記錄與跳轉導航，不託管任何第三方群組內容。部分連結含推廣參數，不影響您的免費使用。",
    unconfiguredNotice: "提示：當前仍有工具的跳轉連結尚未配置（佔位符狀態）。請編輯 public/data/tools.json，將 targetUrl 替換為你的真實推廣連結。"
  }
};

let currentLang = "zh";
let cachedData = null;

function isPlaceholder(url) {
  return !url || url.includes("REPLACE_WITH_YOUR_");
}

function getField(item, field) {
  if (currentLang === "tw" && item[`${field}_tw`]) {
    return item[`${field}_tw`];
  }
  return item[field];
}

function applyStaticI18n() {
  const dict = I18N[currentLang];
  document.documentElement.lang = currentLang === "tw" ? "zh-Hant" : "zh-Hans";
  document.querySelectorAll("[data-i18n]").forEach((el) => {
    const key = el.getAttribute("data-i18n");
    if (dict[key]) {
      el.textContent = dict[key];
    }
  });
}

function renderTools(data) {
  const dict = I18N[currentLang];
  const cardsEl = document.getElementById("cards-grid");
  const tbodyEl = document.getElementById("compare-tbody");
  const updatedEl = document.getElementById("last-updated");
  const noticeEl = document.getElementById("config-notice");

  if (updatedEl && data.site && data.site.lastUpdated) {
    updatedEl.textContent = data.site.lastUpdated;
  }

  const params = new URLSearchParams(window.location.search);
  const isLocal = ["localhost", "127.0.0.1"].includes(window.location.hostname);
  const hasPlaceholder = data.tools.some(
    (t) => t.status !== "down" && isPlaceholder(t.targetUrl)
  );
  if (noticeEl) {
    if (params.get("notice") === "unconfigured" || (isLocal && hasPlaceholder)) {
      noticeEl.textContent = dict.unconfiguredNotice;
      noticeEl.classList.remove("hidden");
    } else {
      noticeEl.classList.add("hidden");
    }
  }

  cardsEl.innerHTML = "";
  tbodyEl.innerHTML = "";

  data.tools.forEach((tool) => {
    const name = getField(tool, "name");
    const badge = getField(tool, "badge");
    const statusText = getField(tool, "statusText");
    const summary = getField(tool, "summary");
    const speed = getField(tool, "speed");
    const coverage = getField(tool, "coverage");
    const highlights = getField(tool, "highlights") || [];

    const isDown = tool.status === "down";
    const goHref = `/go/${encodeURIComponent(tool.slug)}?src=site`;

    const card = document.createElement("article");
    card.className = `card${isDown ? " is-down" : ""}`;

    const btnClass = isDown
      ? "btn btn-disabled"
      : tool.status === "online"
        ? "btn btn-primary"
        : "btn btn-secondary";
    const btnText = isDown
      ? dict.downBtn
      : tool.status === "online"
        ? dict.openBtn
        : dict.backupBtn;

    card.innerHTML = `
      <div>
        <div class="card-header">
          <h3 class="card-title">${escapeHtml(name)}</h3>
          <span class="badge">${escapeHtml(badge)}</span>
        </div>
        <div class="status-pill status-${escapeHtml(tool.status)}">
          <span class="status-dot"></span>
          <span>${escapeHtml(statusText)}</span>
        </div>
        <p class="card-summary">${escapeHtml(summary)}</p>
        <ul class="card-list">
          ${highlights.map((h) => `<li>${escapeHtml(h)}</li>`).join("")}
        </ul>
      </div>
      <div>
        <a class="${btnClass}" href="${isDown ? "#" : goHref}" ${isDown ? 'aria-disabled="true" tabindex="-1"' : 'target="_blank" rel="noopener noreferrer nofollow"'}>
          ${escapeHtml(btnText)}
        </a>
      </div>
    `;
    cardsEl.appendChild(card);

    const tr = document.createElement("tr");
    tr.innerHTML = `
      <td><strong>${escapeHtml(name)}</strong></td>
      <td><span class="status-pill status-${escapeHtml(tool.status)}" style="margin:0"><span class="status-dot"></span>${escapeHtml(statusText)}</span></td>
      <td>${escapeHtml(speed)}</td>
      <td>${escapeHtml(coverage)}</td>
      <td>${
        isDown
          ? `<span style="color:#94a3b8">${escapeHtml(dict.tableDown)}</span>`
          : `<a href="${goHref}" target="_blank" rel="noopener noreferrer nofollow">${escapeHtml(dict.tableOpen)} →</a>`
      }</td>
    `;
    tbodyEl.appendChild(tr);
  });
}

function escapeHtml(str) {
  return String(str ?? "")
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;")
    .replace(/'/g, "&#39;");
}

async function init() {
  const langBtn = document.getElementById("lang-toggle");
  if (langBtn) {
    langBtn.addEventListener("click", () => {
      currentLang = currentLang === "zh" ? "tw" : "zh";
      applyStaticI18n();
      if (cachedData) renderTools(cachedData);
    });
  }

  applyStaticI18n();
  try {
    const res = await fetch("/data/tools.json", { cache: "no-store" });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    cachedData = await res.json();
    renderTools(cachedData);
  } catch (err) {
    console.error("Failed to load tools.json:", err);
  }
}

document.addEventListener("DOMContentLoaded", init);
