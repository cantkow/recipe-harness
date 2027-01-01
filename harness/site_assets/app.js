/* recipe-harness Telemetry Ledger - Interactive SPA */

(function () {
  "use strict";

  const C = window.HarnessCharts;
  const esc = C.esc;
  const fmt = C.fmtNum;

  const state = {
    data: null,
    byId: {},
    modelsBySlug: {},
    recipesBySlug: {},
    detailCache: {},
    recipeDetailCache: {},
    logicTranscriptCache: {},
    logicSelected: null,
    logicQuestionId: null,
    compareIds: [],
    // Overview recent feed mode ("targets" = latest per target, "all" = all recent runs)
    recentMode: "targets",
    // Recipes directory controls
    recipesQuery: "",
    recipesHw: "all",
    recipesFmt: "all",
    recipesModality: "all",
    recipesSort: "recent",
    // Models directory controls
    modelsQuery: "",
    modelsSort: "newest",
    modelsModality: "all",
    modelsHw: "all",
    modelsView: "cards",
    // Leaderboard controls
    lbQuery: "",
    lbHw: "all",
    lbModality: "all",
    lbCap: "all",
    lbPhase: "code",
    lbShowExp: false,
    lbSortKey: "c1",
    lbSortDir: "desc",
    // Overview Pareto controls
    paretoX: "c1_code",
    paretoY: "composite",
    paretoHwHidden: new Set(),
    // Charts Studio controls
    scalePreset: "m5-heavy",
    scaleMetric: "agg",
    scalePhase: "code",
    prefillMode: "off",
    prefillHw: "all",
    heatmapSort: "composite",
    // Quant controls
    quantCat: "all",
    quantMetric: "c1_code",
    // Compare controls
    cmpPhaseMode: "c1",
    // GPU Demos, 3D Games & 3D Voxel Showcase controls
    demoView: "by-demo",
    demoScene: "all",
    demoFilter: "all",
    demoSort: "rank",
    gameView: "by-demo",
    gameScene: "all",
    gameFilter: "all",
    gameSort: "rank",
    voxelView: "by-demo",
    voxelScene: "all",
    voxelFilter: "all",
    voxelSort: "rank",
  };

  /* Helpers */

  function hwBadge(t) {
    const col = C.hwColor(t.hw_key);
    return `<span class="hw-badge hw-${esc(t.hw_key)}"><span class="hw-dot" style="background:${col}"></span>${esc(t.hw_short)}</span>`;
  }

  function fmtGib(v) {
    if (v === null || v === undefined || Number.isNaN(Number(v))) return "-";
    const n = Number(v);
    if (n < 10) return `${fmt(n, 2)} GiB`;
    if (n >= 1000) return `${fmt(n, 0)} GiB`;
    return `${fmt(n, 1)} GiB`;
  }

  function fmtGibRange(lo, hi) {
    const hasLo = lo !== null && lo !== undefined && !Number.isNaN(Number(lo));
    const hasHi = hi !== null && hi !== undefined && !Number.isNaN(Number(hi));
    if (!hasLo && !hasHi) return "-";
    if (!hasLo) return fmtGib(hi);
    if (!hasHi || Math.abs(Number(hi) - Number(lo)) < 0.15) return fmtGib(lo);
    return `${fmt(Number(lo), 1)}-${fmt(Number(hi), 1)} GiB`;
  }

  function wtBadge(w) {
    if (!w || !w.type_short || w.type_short === "Unknown") return `<span class="delta-neu">-</span>`;
    const kind = w.kind || "other";
    const title = w.type || w.type_short;
    return `<span class="wt-badge wt-${esc(kind)}" title="${esc(title)}">${esc(w.type_short)}</span>`;
  }

  function wtSizeCell(w) {
    if (!w || w.weight_gib === null || w.weight_gib === undefined) {
      return w && w.params ? `<span class="mono" style="font-size:11px;color:var(--ink-muted)">${esc(w.params)}</span>` : `<span class="delta-neu">-</span>`;
    }
    const sub = w.params ? `<div class="mono" style="font-size:10.5px;color:var(--ink-muted)">${esc(w.params)}</div>` : "";
    return `<div class="mono" style="font-weight:600;white-space:nowrap" title="${esc(w.note || w.type || "")}">${esc(fmtGib(w.weight_gib))}</div>${sub}`;
  }

  function diskSizeCell(w) {
    if (!w || w.disk_gib === null || w.disk_gib === undefined) return `<span class="delta-neu">-</span>`;
    const hasW = w.weight_gib !== null && w.weight_gib !== undefined;
    const diff = hasW && (Number(w.disk_gib) - Number(w.weight_gib)) >= 1.0;
    const sub = diff ? `<div class="mono" style="font-size:10px;color:var(--ink-muted)" title="${esc(w.note || "")}">+${esc(fmtGib(Number(w.disk_gib) - Number(w.weight_gib)))}</div>` : "";
    return `<div class="mono" style="white-space:nowrap" title="${esc(w.note || "")}">${esc(fmtGib(w.disk_gib))}</div>${sub}`;
  }

  function wtInlineSummary(w) {
    if (!w) return "";
    const parts = [];
    if (w.type_short && w.type_short !== "Unknown") parts.push(wtBadge(w));
    if (w.weight_gib !== null && w.weight_gib !== undefined) {
      parts.push(`<span class="pill" title="${esc(w.note || "Loaded model weights")}">wt ${esc(fmtGib(w.weight_gib))}</span>`);
    }
    if (w.disk_gib !== null && w.disk_gib !== undefined && (w.weight_gib === null || w.weight_gib === undefined || Math.abs(Number(w.disk_gib) - Number(w.weight_gib)) >= 0.5)) {
      parts.push(`<span class="pill" title="${esc(w.note || "Total on-disk storage")}">disk ${esc(fmtGib(w.disk_gib))}</span>`);
    }
    return parts.join("");
  }

  function ctxFmt(n) {
    if (!n) return "";
    if (n >= 1000000) return Math.round(n / 1048576 * 10) / 10 + "M ctx";
    if (n >= 1024) return Math.round(n / 1024) + "k ctx";
    return n + " ctx";
  }

  function getPhaseVal(row, phase) {
    if (!row) return null;
    if (phase === "avg") return row.avg ?? row.median_prompt ?? null;
    return row[phase] ?? row.avg ?? row.median_prompt ?? null;
  }

  function logicTps(m) {
    if (!m) return null;
    if (m.avg_tps !== undefined && m.avg_tps !== null) return m.avg_tps;
    if (m.avg_tokens && m.avg_s > 0) return Math.round((m.avg_tokens / m.avg_s) * 10) / 10;
    return null;
  }

  function questionTps(q) {
    if (!q) return null;
    if (q.tps !== undefined && q.tps !== null) return q.tps;
    if (q.tokens && q.s > 0) return Math.round((q.tokens / q.s) * 10) / 10;
    return null;
  }

  function primarySpeed(t, phase) {
    if (t.ruler && t.ruler.c1) return getPhaseVal(t.ruler.c1, phase || "code");
    if (t.ocr && t.ocr.decode_max) return t.ocr.decode_max;
    return null;
  }

  function peakAggSpeed(t, phase) {
    if (!t.ruler) return null;
    if (phase && phase !== "max" && t.ruler.top) {
      return getPhaseVal(t.ruler.top, phase) ?? t.ruler.peak_agg;
    }
    return t.ruler.peak_agg ?? null;
  }

  function qualityVal(t, key) {
    if (key === "composite") return t.composite_quality;
    const s = (t.suite_off || {})[key];
    return s ? s.pct : null;
  }

  const SITE_ROOT = (function () {
    if (typeof window.__SITE_ROOT__ === "string" && window.__SITE_ROOT__) {
      return window.__SITE_ROOT__.endsWith("/") ? window.__SITE_ROOT__ : window.__SITE_ROOT__ + "/";
    }
    const p = window.location.pathname || "/";
    if (p === "/recipe-harness" || p.startsWith("/recipe-harness/")) return "/recipe-harness/";
    return "/";
  })();

  const SPA_ROUTES = new Set([
    "overview", "recipes", "recipe", "models", "logic", "leaderboard",
    "charts", "quant", "modalities", "compare", "notes", "target",
  ]);
  let _initialRoutePending = typeof window.__INITIAL_ROUTE__ === "string" ? window.__INITIAL_ROUTE__ : null;

  function assetUrl(rel) {
    const s = String(rel || "");
    if (!s || /^(https?:|mailto:|data:|#)/i.test(s)) return s;
    return SITE_ROOT + s.replace(/^\/+/, "");
  }

  function absAssetUrl(rel) {
    const u = assetUrl(rel);
    if (!u) return "";
    try {
      const base = (state.data && state.data.site_url) ? state.data.site_url.replace(/\/+$/, "") + "/" : window.location.href;
      return new URL(u, base).href;
    } catch (_) {
      return u;
    }
  }

  function routeUrl(target) {
    const raw = String(target || "").replace(/^#\/?/, "");
    const qIdx = raw.indexOf("?");
    const pathPart = (qIdx >= 0 ? raw.slice(0, qIdx) : raw).replace(/^\/+|\/+$/g, "");
    const queryPart = qIdx >= 0 ? raw.slice(qIdx) : "";
    if (!pathPart || pathPart === "overview") {
      return SITE_ROOT + queryPart;
    }
    return SITE_ROOT + pathPart + "/" + queryPart;
  }

  function navigate(hash) {
    if (window.location.protocol === "file:") {
      window.location.hash = hash;
      return;
    }
    _initialRoutePending = null;
    const nextUrl = routeUrl(hash);
    try {
      if (window.location.pathname + window.location.search !== nextUrl || window.location.hash) {
        window.history.pushState(null, "", nextUrl);
      }
    } catch (_) {
      window.location.hash = hash;
      return;
    }
    render();
  }

  function openTarget(id) {
    navigate("#/target/" + encodeURIComponent(id));
  }

  function openModel(slug) {
    navigate("#/models/" + encodeURIComponent(slug));
  }

  function openRecipe(slug) {
    navigate("#/recipe/" + encodeURIComponent(slug));
  }

  function specMinTtft(sp) {
    if (!sp || !sp.by_phase) return null;
    const vals = Object.values(sp.by_phase)
      .map((c) => (c && c.drafted_ttft !== null && c.drafted_ttft !== undefined ? Number(c.drafted_ttft) : null))
      .filter((v) => v !== null && !Number.isNaN(v));
    return vals.length ? Math.min(...vals) : null;
  }

  function targetHeadlineSpeed(t) {
    if (!t) return null;
    if (t.modality === "music" && t.music && t.music.peak_rt) {
      return { value: t.music.peak_rt, unit: "x RT", sub: "25 Hz 48 kHz stereo music" };
    }
    if (t.modality === "speech" && t.speech && t.speech.peak_rt) {
      return { value: t.speech.peak_rt, unit: "x RT", sub: "speech real-time factor" };
    }
    if (t.modality === "ocr" && t.ocr && t.ocr.decode_max) {
      return { value: t.ocr.decode_max, unit: "tok/s", sub: "document OCR decode" };
    }
    if (t.modality === "video" && t.videos && t.videos.base_s) {
      return { value: t.videos.base_s, unit: "s", sub: t.videos.base_label || "512x320 25f" };
    }
    if (t.modality === "image" && t.images && (t.images.base_s || t.images.euler_50_s)) {
      const sVal = t.images.base_s || t.images.euler_50_s;
      return { value: sVal, unit: "s", sub: t.images.base_label || "1024x1024" };
    }
    const c1 = t.ruler && t.ruler.c1 ? t.ruler.c1 : null;
    if (c1 && (c1.code || c1.avg || c1.median_prompt)) {
      return {
        value: c1.code || c1.avg || c1.median_prompt,
        unit: "tok/s",
        sub: c1.prose ? `prose ${fmt(c1.prose, 1)} / list ${fmt(c1.list, 1)}` : "1-stream ruler",
      };
    }
    if (t.speculative && t.speculative.drafted_tps) {
      return {
        value: t.speculative.drafted_tps,
        unit: "tok/s",
        sub: t.speculative.plain_tps ? `drafted vs ${fmt(t.speculative.plain_tps, 1)} plain` : "speculative decode",
      };
    }
    if (t.logic) {
      const ot = logicTps(t.logic.off);
      const tt = logicTps(t.logic.thinking);
      const best = ot !== null && tt !== null ? Math.max(ot, tt) : (ot ?? tt);
      if (best !== null) {
        return {
          value: best,
          unit: "tok/s",
          sub: ot !== null && tt !== null ? `logic off ${fmt(ot, 1)} / think ${fmt(tt, 1)}` : "logic gate decode",
        };
      }
    }
    return null;
  }

  /* Permalinks & Clipboard */

  const LINK_SVG = `<svg viewBox="0 0 16 16" width="12" height="12" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><path d="M6.5 9.5l3-3M5 7L3.5 8.5a2.5 2.5 0 0 0 3.5 3.5L8.5 10.5M11 9l1.5-1.5a2.5 2.5 0 0 0-3.5-3.5L7.5 5.5" stroke-linecap="round" stroke-linejoin="round"/></svg>`;
  const GH_SVG = `<svg viewBox="0 0 16 16" width="12" height="12" fill="currentColor" aria-hidden="true"><path d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27.68 0 1.36.09 2 .27 1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.013 8.013 0 0016 8c0-4.42-3.58-8-8-8z"/></svg>`;
  const X_SVG = `<svg viewBox="0 0 24 24" width="13" height="13" fill="currentColor" aria-hidden="true"><path d="M18.244 2.25h3.308l-7.227 8.26 8.502 11.24H16.17l-5.214-6.817L4.99 21.75H1.68l7.73-8.835L1.254 2.25H8.08l4.713 6.231zm-1.161 17.52h1.833L7.084 4.126H5.117z"/></svg>`;

  function parseCreditSource(meta) {
    const url = String((meta && meta.credit) || "").trim();
    if (!url) return null;
    const rawLabel = String((meta && meta.credit_label) || "").trim();
    const xMatch = url.match(/^https?:\/\/(?:www\.)?(?:x|twitter)\.com\/([^/?#]+)(?:\/status\/(\d+))?/i);
    if (xMatch) {
      const handle = xMatch[1].replace(/^@/, "");
      return {
        url,
        isX: true,
        handle: `@${handle}`,
        profileUrl: `https://x.com/${handle}`,
        label: rawLabel || `@${handle}`,
        postId: xMatch[2] || "",
      };
    }
    return {
      url,
      isX: false,
      handle: rawLabel || url,
      profileUrl: url,
      label: rawLabel || url,
      postId: "",
    };
  }

  function renderPromptCreditPill(meta) {
    const c = parseCreditSource(meta);
    if (!c) return "";
    const text = c.isX ? `Prompt by ${c.handle} on X` : `Prompt credit: ${c.label}`;
    return `<a class="prompt-credit-pill" href="${esc(c.url)}" target="_blank" rel="noopener" title="View original prompt post (${esc(c.url)})">${c.isX ? X_SVG : LINK_SVG}<span>${esc(text)}</span><span aria-hidden="true">&#8599;</span></a>`;
  }

  function renderPromptCreditBanner(meta) {
    const c = parseCreditSource(meta);
    if (!c) return "";
    const benchName = (meta && (meta.short || meta.title)) ? (meta.short || meta.title) : "This benchmark";
    const bodyHtml = c.isX
      ? `The <strong>${esc(benchName)}</strong> benchmark prompt was created by <a class="prompt-credit-author" href="${esc(c.profileUrl)}" target="_blank" rel="noopener">${esc(c.handle)}</a> on <strong>X (x.com)</strong>. Original post: <a class="prompt-credit-author mono" href="${esc(c.url)}" target="_blank" rel="noopener">${esc(c.url.replace(/^https?:\/\//, ""))}</a>`
      : `The <strong>${esc(benchName)}</strong> benchmark prompt is credited to <a class="prompt-credit-author" href="${esc(c.url)}" target="_blank" rel="noopener">${esc(c.label)}</a>.`;
    return `<div class="prompt-credit-banner" role="note" aria-label="Prompt author attribution">
      <div class="prompt-credit-main">
        <span class="prompt-credit-icon">${c.isX ? X_SVG : LINK_SVG}</span>
        <div>
          <div class="prompt-credit-kicker">Prompt Attribution</div>
          <div class="prompt-credit-text">${bodyHtml}</div>
        </div>
      </div>
      <div class="prompt-credit-actions">
        ${c.isX ? `<a class="btn btn-subtle btn-sm" href="${esc(c.profileUrl)}" target="_blank" rel="noopener">${X_SVG} ${esc(c.handle)}</a>` : ""}
        <a class="btn btn-primary btn-sm" href="${esc(c.url)}" target="_blank" rel="noopener">View Original X Post &#8599;</a>
      </div>
    </div>`;
  }

  function recipePill(url, repo, label) {
    if (!url) return "";
    const slug = (repo || "").split("/").pop() || "";
    if (slug && state.recipesBySlug && state.recipesBySlug[slug.toLowerCase()]) {
      const rslug = state.recipesBySlug[slug.toLowerCase()].slug;
      return `<a class="recipe-pill" href="${esc(routeUrl("recipe/" + encodeURIComponent(rslug)))}" onclick="event.stopPropagation()" title="Open mirrored recipe: ${esc(repo || rslug)}">${GH_SVG} ${esc(label || "recipe")}</a>`;
    }
    return `<a class="recipe-pill" href="${esc(url)}" target="_blank" rel="noopener" onclick="event.stopPropagation()" title="GitHub recipe: ${esc(repo || url)}">${GH_SVG} ${esc(label || "recipe")}</a>`;
  }

  function recipeBtn(url, repo, label, cls) {
    if (!url) return "";
    const slug = (repo || "").split("/").pop() || "";
    if (slug && state.recipesBySlug && state.recipesBySlug[slug.toLowerCase()]) {
      const rslug = state.recipesBySlug[slug.toLowerCase()].slug;
      return `<a class="${cls || "icon-copy-btn"}" href="${esc(routeUrl("recipe/" + encodeURIComponent(rslug)))}" onclick="event.stopPropagation()" title="Open published recipe: ${esc(repo || rslug)}">${GH_SVG} ${esc(label || "Recipe")}</a>`;
    }
    return `<a class="${cls || "icon-copy-btn"}" href="${esc(url)}" target="_blank" rel="noopener" onclick="event.stopPropagation()" title="Open GitHub recipe: ${esc(repo || url)}">${GH_SVG} ${esc(label || "Recipe")}</a>`;
  }

  function mirrorEnabled() {
    return Boolean(state.data && state.data.mirror && state.data.mirror.enabled);
  }

  function encodePathSegments(relPath) {
    return String(relPath || "")
      .split("/")
      .filter(Boolean)
      .map((seg) => encodeURIComponent(seg))
      .join("/");
  }

  function fmtBytes(n) {
    const v = Number(n || 0);
    if (!Number.isFinite(v) || v <= 0) return "0 B";
    if (v < 1024) return `${v} B`;
    if (v < 1024 * 1024) return `${(v / 1024).toFixed(1)} KB`;
    return `${(v / (1024 * 1024)).toFixed(2)} MB`;
  }

  function siteBaseUrl() {
    if (window.location.protocol === "file:") {
      const u = new URL(window.location.href);
      u.hash = "";
      u.search = "";
      if (u.pathname.endsWith("/index.html")) {
        u.pathname = u.pathname.slice(0, -"index.html".length);
      } else if (!u.pathname.endsWith("/")) {
        u.pathname += "/";
      }
      return u.href;
    }
    return window.location.origin + SITE_ROOT;
  }

  function permalinkUrl(cleanPath) {
    if (!cleanPath) return siteBaseUrl();
    if (/^https?:\/\//i.test(cleanPath)) return cleanPath;
    if (cleanPath.startsWith("#")) return window.location.origin + routeUrl(cleanPath);
    return siteBaseUrl() + cleanPath.replace(/^\/+/, "");
  }

  function syncHash(hashPath) {
    if (!hashPath) return;
    if (window.location.protocol === "file:") {
      if (window.location.hash === hashPath) return;
      try {
        window.history.replaceState(null, "", hashPath);
      } catch (_) {}
      return;
    }
    const nextUrl = routeUrl(hashPath);
    if (window.location.pathname + window.location.search === nextUrl && !window.location.hash) return;
    try {
      window.history.replaceState(null, "", nextUrl);
    } catch (_) {
      // Ignore history API restrictions in opaque origins
    }
  }

  let _toastTimer = null;
  function showCopyToast(url) {
    const el = document.getElementById("copy-toast");
    if (!el) return;
    el.textContent = "Copied link: " + url;
    el.hidden = false;
    clearTimeout(_toastTimer);
    _toastTimer = setTimeout(() => { el.hidden = true; }, 2400);
  }

  async function copyText(text, btn) {
    let ok = false;
    if (navigator.clipboard && navigator.clipboard.writeText) {
      try {
        await navigator.clipboard.writeText(text);
        ok = true;
      } catch (_) {}
    }
    if (!ok) {
      const ta = document.createElement("textarea");
      ta.value = text;
      ta.setAttribute("readonly", "");
      ta.style.position = "fixed";
      ta.style.opacity = "0";
      document.body.appendChild(ta);
      ta.select();
      try {
        ok = document.execCommand("copy");
      } catch (_) {}
      document.body.removeChild(ta);
    }
    if (btn) {
      const orig = btn.dataset.origHtml || btn.innerHTML;
      btn.dataset.origHtml = orig;
      btn.classList.add("copied");
      btn.textContent = ok ? "Copied!" : "Copy failed";
      clearTimeout(btn._copyTimer);
      btn._copyTimer = setTimeout(() => {
        btn.innerHTML = orig;
        btn.classList.remove("copied");
      }, 1800);
    }
    if (ok) showCopyToast(text);
    return ok;
  }

  function bindCopyButtons(container) {
    if (!container) return;
    container.querySelectorAll("[data-copy-link]").forEach((btn) => {
      if (btn.dataset.copyBound) return;
      btn.dataset.copyBound = "1";
      btn.addEventListener("click", (e) => {
        e.preventDefault();
        e.stopPropagation();
        const url = permalinkUrl(btn.dataset.copyLink);
        copyText(url, btn);
      });
    });
    bindRawCopyButtons(container);
  }

  function scrollToEl(el) {
    if (!el) return;
    requestAnimationFrame(() => {
      el.scrollIntoView({ behavior: "smooth", block: "start" });
    });
  }

  /* Compare Tray */

  function toggleCompare(id, force) {
    const idx = state.compareIds.indexOf(id);
    const shouldAdd = force !== undefined ? force : idx === -1;
    if (shouldAdd && idx === -1) {
      if (state.compareIds.length >= 4) {
        state.compareIds.shift();
      }
      state.compareIds.push(id);
    } else if (!shouldAdd && idx !== -1) {
      state.compareIds.splice(idx, 1);
    }
    syncCompareUI();
  }

  function syncCompareUI() {
    const badge = document.getElementById("compare-count");
    const tray = document.getElementById("compare-tray");
    const chips = document.getElementById("compare-tray-chips");
    if (!badge || !tray || !chips) return;

    const n = state.compareIds.length;
    badge.textContent = String(n);
    badge.hidden = n === 0;

    const route = currentRoute().name;
    tray.hidden = n === 0 || route === "compare";

    chips.innerHTML = state.compareIds
      .map((id) => {
        const t = state.byId[id];
        const lbl = t ? t.target : id;
        return `<span class="tray-chip">${esc(lbl)}<button type="button" data-rm="${esc(id)}" aria-label="Remove">&times;</button></span>`;
      })
      .join("");

    chips.querySelectorAll("[data-rm]").forEach((btn) => {
      btn.addEventListener("click", () => {
        toggleCompare(btn.dataset.rm, false);
        // Update any visible checkbox
        document.querySelectorAll(`.cmp-check[data-tid="${CSS.escape(btn.dataset.rm)}"]`).forEach((cb) => {
          cb.checked = false;
        });
      });
    });
  }

  /* Theme */

  function initTheme() {
    const saved = localStorage.getItem("rh-theme");
    const theme = saved === "light" || saved === "dark" ? saved : "dark";
    document.documentElement.setAttribute("data-theme", theme);
    const btn = document.getElementById("theme-toggle");
    if (btn) {
      btn.addEventListener("click", () => {
        const cur = document.documentElement.getAttribute("data-theme");
        const next = cur === "dark" ? "light" : "dark";
        document.documentElement.setAttribute("data-theme", next);
        localStorage.setItem("rh-theme", next);
      });
    }
  }

  /* Search Command Palette */

  function initSearchModal() {
    const modal = document.getElementById("search-modal");
    const input = document.getElementById("search-modal-input");
    const list = document.getElementById("search-modal-results");
    const openBtn = document.getElementById("open-search");
    let activeIdx = 0;
    let currentMatches = [];

    function open() {
      modal.hidden = false;
      input.value = "";
      activeIdx = 0;
      renderResults("");
      setTimeout(() => input.focus(), 10);
    }

    function close() {
      modal.hidden = true;
    }

    function renderResults(q) {
      if (!state.data) return;
      const needle = (q || "").trim().toLowerCase();
      const recipeHits = (state.data.recipes || [])
        .filter((rec) => {
          if (!needle) return false;
          const hay = [
            rec.slug,
            rec.title,
            rec.repo,
            rec.description,
            ...(rec.hardware || []),
            ...(rec.formats || []),
            ...(rec.topics || []),
          ].join(" ").toLowerCase();
          return hay.includes(needle);
        })
        .slice(0, 6)
        .map((rec) => ({ kind: "recipe", item: rec }));

      const modelHits = (state.data.models || [])
        .filter((mod) => {
          if (!needle) return true;
          const mTargets = (mod.targets || []).map((id) => state.byId[id]).filter(Boolean);
          const hay = [
            mod.name,
            mod.slug,
            mod.tagline,
            mod.modality,
            ...(mod.hardware || []).map((h) => h.hw_short),
            ...(mod.recipes || []).map((r) => r.repo),
            ...mTargets.map((t) => `${t.target} ${t.model_name}`),
          ].join(" ").toLowerCase();
          return hay.includes(needle);
        })
        .slice(0, needle ? 6 : 5)
        .map((mod) => ({ kind: "model", item: mod }));

      const targetHits = state.data.targets
        .filter((t) => {
          if (!needle) return !t.experimental;
          const hay = `${t.target} ${t.model_name} ${t.hardware} ${t.family} ${t.engine} ${t.modality} ${t.recipe_repo || ""}`.toLowerCase();
          return hay.includes(needle);
        })
        .sort((a, b) => (b.last_started || b.last_date || "").localeCompare(a.last_started || a.last_date || "") || b.runs_count - a.runs_count)
        .slice(0, 10)
        .map((t) => ({ kind: "target", item: t }));

      currentMatches = [...recipeHits, ...modelHits, ...targetHits];

      if (activeIdx >= currentMatches.length) activeIdx = 0;
      if (!currentMatches.length) {
        list.innerHTML = `<div style="padding:18px;text-align:center;color:var(--ink-muted);font-size:13px">No matching recipes, models, or targets.</div>`;
        return;
      }

      list.innerHTML = currentMatches
        .map((entry, i) => {
          if (entry.kind === "recipe") {
            const rec = entry.item;
            const bs = rec.best_speed ? `${fmt(rec.best_speed.value, 1)} ${rec.best_speed.unit}` : `${(rec.targets || []).length} targets`;
            return `<div class="search-result-row ${i === activeIdx ? "active" : ""}" data-idx="${i}">
              <div>
                <div style="font-weight:600;font-size:13.5px;display:flex;align-items:center;gap:6px">
                  <span class="pill pill-pass" style="font-size:10px;padding:1px 6px">Recipe</span>
                  <span>${esc(rec.slug)}</span>
                </div>
                <div style="font-family:var(--font-mono);font-size:11px;color:var(--ink-muted)">${esc((rec.hardware || []).join(", ") || rec.engine || rec.repo)}</div>
              </div>
              <span class="pill">${esc(bs)}</span>
            </div>`;
          }
          if (entry.kind === "model") {
            const mod = entry.item;
            const bs = mod.best_speed ? `${fmt(mod.best_speed.value, 1)} ${mod.best_speed.unit}` : `${mod.runs_count} runs`;
            return `<div class="search-result-row ${i === activeIdx ? "active" : ""}" data-idx="${i}">
              <div>
                <div style="font-weight:600;font-size:13.5px;display:flex;align-items:center;gap:6px">
                  <span class="pill pill-info" style="font-size:10px;padding:1px 6px">Model</span>
                  <span>${esc(mod.name)}</span>
                </div>
                <div style="font-family:var(--font-mono);font-size:11px;color:var(--ink-muted)">${mod.target_count} ${mod.target_count === 1 ? "config" : "configs"} &middot; ${mod.runs_count} runs &middot; ${(mod.hardware || []).map((h) => h.hw_short).join(", ")}</div>
              </div>
              <span class="pill">${esc(bs)}</span>
            </div>`;
          }
          const t = entry.item;
          const hs = targetHeadlineSpeed(t);
          const right = hs ? `${fmt(hs.value, 1)} ${hs.unit}` : `${t.runs_count} runs`;
          return `<div class="search-result-row ${i === activeIdx ? "active" : ""}" data-idx="${i}">
            <div>
              <div style="font-weight:600;font-size:13.5px">${esc(t.model_name)}</div>
              <div style="font-family:var(--font-mono);font-size:11px;color:var(--ink-muted)">${esc(t.target)} &middot; ${esc(t.hw_short)}</div>
            </div>
            <span class="pill">${esc(right)}</span>
          </div>`;
        })
        .join("");

      list.querySelectorAll(".search-result-row").forEach((row) => {
        row.addEventListener("click", () => {
          const entry = currentMatches[Number(row.dataset.idx)];
          close();
          if (!entry) return;
          if (entry.kind === "recipe") openRecipe(entry.item.slug);
          else if (entry.kind === "model") openModel(entry.item.slug);
          else openTarget(entry.item.target);
        });
      });
    }

    openBtn.addEventListener("click", open);
    modal.addEventListener("click", (e) => {
      if (e.target === modal) close();
    });
    input.addEventListener("input", () => {
      activeIdx = 0;
      renderResults(input.value);
    });
    input.addEventListener("keydown", (e) => {
      if (e.key === "Escape") {
        close();
      } else if (e.key === "ArrowDown") {
        e.preventDefault();
        activeIdx = (activeIdx + 1) % Math.max(1, currentMatches.length);
        renderResults(input.value);
      } else if (e.key === "ArrowUp") {
        e.preventDefault();
        activeIdx = (activeIdx - 1 + Math.max(1, currentMatches.length)) % Math.max(1, currentMatches.length);
        renderResults(input.value);
      } else if (e.key === "Enter" && currentMatches[activeIdx]) {
        e.preventDefault();
        const entry = currentMatches[activeIdx];
        close();
        if (entry.kind === "model") openModel(entry.item.slug);
        else openTarget(entry.item.target);
      }
    });

    document.addEventListener("keydown", (e) => {
      if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === "k") {
        e.preventDefault();
        if (modal.hidden) open();
        else close();
      } else if (e.key === "/" && !modal.hidden === false) {
        const tag = (document.activeElement && document.activeElement.tagName || "").toLowerCase();
        if (tag !== "input" && tag !== "textarea" && tag !== "select") {
          e.preventDefault();
          open();
        }
      } else if (e.key === "Escape" && !modal.hidden) {
        close();
      }
    });
  }

  /* Routing */

  function currentRoute() {
    let raw = "";
    const hash = window.location.hash || "";
    if (hash.startsWith("#/")) {
      raw = hash.replace(/^#\/?/, "");
      _initialRoutePending = null;
      if (window.location.protocol !== "file:") {
        try {
          window.history.replaceState(null, "", routeUrl(raw));
        } catch (_) {}
      }
    } else if (_initialRoutePending) {
      raw = _initialRoutePending;
      _initialRoutePending = null;
      if (window.location.search) {
        raw += (raw.includes("?") ? "&" : "?") + window.location.search.slice(1);
      }
    } else if (window.location.protocol !== "file:") {
      let rel = window.location.pathname || "/";
      if (rel.startsWith(SITE_ROOT)) {
        rel = rel.slice(SITE_ROOT.length);
      } else {
        rel = rel.replace(/^\/+/, "");
      }
      rel = rel.replace(/\/?index\.html$/i, "").replace(/^\/+|\/+$/g, "");
      raw = (rel || "overview") + (window.location.search || "");
    } else {
      raw = "overview";
    }
    const qIdx = raw.indexOf("?");
    const pathPart = qIdx >= 0 ? raw.slice(0, qIdx) : raw;
    const queryPart = qIdx >= 0 ? raw.slice(qIdx + 1) : "";
    const parts = pathPart.split("/").filter(Boolean);
    const params = new URLSearchParams(queryPart);
    const name = parts[0] || "overview";
    const rest = parts.slice(1).map((p) => {
      try { return decodeURIComponent(p); } catch (_) { return p; }
    });
    return { name, arg: rest[0] || null, rest, params };
  }

  function updateActiveNav(name, arg) {
    let activeKey = name;
    if (name === "modalities" && (arg === "demos" || arg === "voxel")) {
      activeKey = "modalities/demos";
    }
    document.querySelectorAll("#nav-links a, #mobile-nav a").forEach((a) => {
      a.classList.toggle("active", a.dataset.route === activeKey);
    });
  }

  /* VIEW 1: OVERVIEW */

  function renderOverview(app) {
    const d = state.data;
    const m = d.meta;
    const rec = m.records;

    // Compute live 10-question logic gate summary for the overview spotlight
    const logicTargets = d.targets.filter((t) => t.logic && (t.logic.off || t.logic.thinking));
    const logicOffPcts = logicTargets.map((t) => t.logic.off && t.logic.off.pct).filter((v) => v !== null && v !== undefined);
    const logicThPcts = logicTargets.map((t) => t.logic.thinking && t.logic.thinking.pct).filter((v) => v !== null && v !== undefined);
    const logicAvgOff = logicOffPcts.length ? logicOffPcts.reduce((a, b) => a + b, 0) / logicOffPcts.length : null;
    const logicAvgTh = logicThPcts.length ? logicThPcts.reduce((a, b) => a + b, 0) / logicThPcts.length : null;

    const recentAll = d.recent_runs || [];
    const recentUnique = (d.latest_per_target && d.latest_per_target.length) ? d.latest_per_target : recentAll;
    const recentRuns = state.recentMode === "all" ? recentAll : recentUnique;
    const newestRun = recentUnique[0] || recentAll[0] || null;
    const latestDay = m.date_max || (newestRun ? newestRun.day : "");

    // Pick compelling spotlights dynamically from actual ledger data (newest run always featured!)
    const spotDefs = [
      ...(logicTargets.length ? [{
        id: "__logic_gate__",
        href: "#/logic",
        tag: "Default Initial Gate",
        accent: "var(--c-draft)",
        badgeHtml: `<span class="pill pill-draft">${logicTargets.length} live endpoints</span>`,
        title: "10-Question Logic + Gate",
        metric: () => (logicAvgOff !== null && logicAvgTh !== null)
          ? `${fmt(logicAvgOff, 1)}% -> ${fmt(logicAvgTh, 1)}%`
          : `${logicTargets.length} evaluated`,
        desc: () => `Default 2-3 minute benchmark (Thinking Off vs Thinking On, Structured, Tools, Vision, Speculative) with Before/After Chain-of-Thought traces and direct test links.`,
      }] : []),
      ...(newestRun && state.byId[newestRun.target] ? [{
        id: "__newest_run__",
        href: `#/target/${encodeURIComponent(newestRun.target)}/${newestRun.run}`,
        recipe_url: newestRun.recipe_url,
        recipe_repo: newestRun.recipe_repo,
        tag: `Latest Run (${newestRun.started})`,
        accent: "var(--c-5090)",
        badgeHtml: hwBadge(state.byId[newestRun.target]),
        title: newestRun.model_name,
        metric: () => {
          if (newestRun.logic && newestRun.logic.thinking && newestRun.logic.off) {
            return `${newestRun.logic.off.right}/${newestRun.logic.off.n} -> ${newestRun.logic.thinking.right}/${newestRun.logic.thinking.n}`;
          }
          if (newestRun.ruler_c1) return `${fmt(newestRun.ruler_c1, 1)} tok/s`;
          return newestRun.plan;
        },
        desc: () => {
          const bits = [];
          if (newestRun.logic && newestRun.logic.thinking && newestRun.logic.thinking.avg_tps) {
            bits.push(`Logic ${fmt(newestRun.logic.thinking.avg_tps, 1)} tok/s`);
          }
          if (newestRun.speculative && newestRun.speculative.speedup) {
            bits.push(`Spec ${fmt(newestRun.speculative.speedup, 2)}x (${fmt(newestRun.speculative.drafted_tps, 1)} vs ${fmt(newestRun.speculative.plain_tps, 1)} tok/s, ${newestRun.speculative.parity_passed}/${newestRun.speculative.parity_total} exact)`);
          }
          if (newestRun.vision && !newestRun.vision.skipped && newestRun.vision.n) {
            bits.push(`Vision ${newestRun.vision.right}/${newestRun.vision.n}`);
          }
          if (newestRun.prefill && newestRun.prefill.peak_tps) {
            const kTok = newestRun.prefill.max_tokens ? ` (${Math.round(newestRun.prefill.max_tokens / 1000)}K)` : "";
            bits.push(`Prefill ${fmt(newestRun.prefill.peak_tps, 0)} tok/s${kTok}`);
          }
          return bits.length ? bits.join(" · ") : `Latest recorded run (${newestRun.run}) on ${newestRun.hw_short}.`;
        },
      }] : []),
      {
        id: "glm53-derisked-exl3-m5",
        tag: "1M Context Metal",
        accent: "var(--c-m5-512)",
        metric: (t) => `${fmt(primarySpeed(t, "code"), 1)} tok/s`,
        desc: () => `GLM-5.3-DERISKED-Cyber EXL3 4bpw + DFlash2 at 1M context on M5 Ultra 512 GB. GSM8K 243/250, MMLU 295/342, Tools 58/60.`,
      },
      {
        id: "qwen38-27b-5090-mlx4",
        tag: "Peak 1-Stream Decode",
        accent: "var(--c-5090)",
        metric: (t) => `${fmt(primarySpeed(t, "code"), 1)} tok/s`,
        desc: () => `Fastest single-stream code decode in the ledger: Qwen3.8-27B MLX 4-bit + DFlash2 on 1x RTX 5090 across 81 tracked runs.`,
      },
      {
        id: "ornith-15-122b-yarn1m-native-m5",
        tag: "Peak Aggregate",
        accent: "var(--c-m5)",
        metric: (t) => `${fmt(peakAggSpeed(t, "max"), 1)} tok/s`,
        desc: () => `Ornith-1.5-122B 4-bit MLX affine with YaRN x4 to 1M context hitting 871.1 tok/s total across 4 concurrent streams on M5 Ultra.`,
      },
      {
        id: "zonos3-mini-5090",
        tag: "Speech & Editing",
        accent: "var(--c-draft)",
        metric: (t) => `${fmt(t.speech && (t.speech.peak_conc_rt || t.speech.peak_rt), 1)}x RT`,
        desc: () => `ZONOS3 Mini TTS & /v1/audio/edit: 60.6x real-time across 4 concurrent requests, 0.03 s first byte, 7/7 speech plans passing.`,
      },
    ].filter((s) => s.href || state.byId[s.id]);

    function renderRecentRunRow(r, idx) {
      const isFresh = latestDay && r.day === latestDay;
      const runHash = `#/target/${encodeURIComponent(r.target)}/${r.run}`;
      const runClean = `target/${r.target}/${r.run}/`;
      const stCls = r.status === "done" || r.status === "published" ? "pill-pass" : (r.status || "").startsWith("abort") ? "pill-fail" : "pill-warn";
      const pills = [];
      if (r.logic && (r.logic.off || r.logic.thinking)) {
        const lo = r.logic.off;
        const lt = r.logic.thinking;
        if (lo && lt) {
          const tps = lt.avg_tps || lo.avg_tps;
          pills.push(`<span class="pill ${lt.right === lt.n ? "pill-pass" : "pill-warn"}">logic ${lo.right}/${lo.n} &rarr; ${lt.right}/${lt.n}${tps ? " (" + fmt(tps, 1) + " tok/s)" : ""}</span>`);
        } else {
          const m1 = lt || lo;
          pills.push(`<span class="pill ${m1.right === m1.n ? "pill-pass" : "pill-warn"}">logic ${m1.right}/${m1.n}${m1.avg_tps ? " (" + fmt(m1.avg_tps, 1) + " tok/s)" : ""}</span>`);
        }
      }
      if (r.speculative && r.speculative.speedup) {
        const sp = r.speculative;
        const parOk = !sp.parity_total || sp.parity_passed === sp.parity_total;
        pills.push(`<span class="pill ${parOk ? "pill-draft" : "pill-fail"}" title="Drafted ${fmt(sp.drafted_tps, 1)} vs plain ${fmt(sp.plain_tps, 1)} tok/s, parity ${sp.parity_passed}/${sp.parity_total}">spec ${fmt(sp.speedup, 2)}x (${fmt(sp.drafted_tps, 1)} tok/s)</span>`);
      }
      if (r.vision) {
        if (r.vision.skipped) pills.push(`<span class="pill">vis: text-only</span>`);
        else if (r.vision.n) pills.push(`<span class="pill ${r.vision.right === r.vision.n ? "pill-pass" : "pill-fail"}">vis ${r.vision.right}/${r.vision.n}</span>`);
      }
      if (r.structured_ok !== null && r.structured_ok !== undefined) {
        pills.push(`<span class="pill ${r.structured_ok ? "pill-pass" : "pill-fail"}">struct ${r.structured_ok ? "PASS" : "FAIL"}</span>`);
      }
      if (r.tools_ok !== null && r.tools_ok !== undefined) {
        pills.push(`<span class="pill ${r.tools_ok ? "pill-pass" : "pill-fail"}">tools ${r.tools_ok ? "PASS" : "FAIL"}</span>`);
      }
      if (!pills.length && r.ruler_c1) {
        pills.push(`<span class="pill pill-info">1s ${fmt(r.ruler_c1, 1)} tok/s</span>`);
      }
      if (r.prefill && r.prefill.peak_tps) {
        const kLabel = r.prefill.max_tokens >= 1024 ? `${Math.round(r.prefill.max_tokens / 1024)}K` : `${r.prefill.max_tokens} tok`;
        pills.push(`<span class="pill pill-info" title="Peak prefill ${fmt(r.prefill.peak_tps, 1)} tok/s; ${r.prefill.max_tokens} tokens in ${fmt(r.prefill.max_seconds, 2)}s">prefill ${fmt(r.prefill.peak_tps, 0)} tok/s (${kLabel})</span>`);
      }
      if (r.suite_count) {
        pills.push(`<span class="pill">${r.suite_count} suites</span>`);
      }
      const targetObj = state.byId[r.target];
      const isGamePlan = r.plan === "torchlight-depths" || r.plan === "demo-torchlight-depths";
      const isDemoPlan = r.plan === "gpu-demo" || r.plan === "demo-suite" || String(r.plan || "").startsWith("demo-");
      const isVoxelPlan = r.plan === "voxel" || String(r.plan || "").startsWith("voxel-");
      let quickGameUrl = "";
      if (Array.isArray(r.games) && r.games.length) {
        const gOk = r.games.filter((g) => g && g.ok).length;
        const gRend = r.games.find((g) => g && g.rendered && g.html_file) || r.games.find((g) => g && g.html_file);
        if (gRend && gRend.html_file) quickGameUrl = assetUrl(gRend.html_file);
        const gCls = gOk > 0 ? "pill-pass" : (gRend ? "pill-warn" : "pill-fail");
        pills.push(`<span class="pill ${gCls}">Torchlight Depths: ${gOk > 0 ? "PASS" : (gRend ? "Rendered" : "FAIL")}</span>`);
      }
      if (targetObj && (isGamePlan || isDemoPlan || isVoxelPlan || !pills.length)) {
        const gm = getTargetGames(targetObj);
        const gd = getTargetGpuShaders(targetObj);
        const vx = getTargetVoxels(targetObj);
        if (gm.length && !(Array.isArray(r.games) && r.games.length) && (isGamePlan || !pills.length)) {
          const gScore = scoreTargetAcrossSuite(targetObj, gm);
          const gBest = evalDemoEntry(targetObj, gm[0]).bestMode;
          if (!quickGameUrl && gBest && gBest.html_file) quickGameUrl = assetUrl(gBest.html_file);
          const gLbl = gScore.isRef
            ? "Torchlight Depths: Ref"
            : `Torchlight Depths: ${gScore.totalPassModes}/${gScore.totalModes} pass`;
          const gCls = gScore.isRef ? "pill-ref" : (gScore.totalPassModes > 0 ? "pill-pass" : (gScore.totalRenderedModes > 0 ? "pill-warn" : "pill-fail"));
          pills.push(`<span class="pill ${gCls}">${esc(gLbl)}</span>`);
        }
        if (gd.length && ((isDemoPlan && !isGamePlan) || !pills.length)) {
          const score = scoreTargetAcrossSuite(targetObj, gd);
          const lbl = score.isRef
            ? `GPU Demos: ${gd.length}/${gd.length} Ref`
            : `GPU Demos: ${score.totalPassModes}/${score.totalModes} pass (${score.totalRenderedModes}/${score.totalModes} rendered)`;
          const cls = score.isRef ? "pill-ref" : (score.totalPassModes > 0 ? "pill-pass" : (score.totalRenderedModes > 0 ? "pill-warn" : "pill-fail"));
          pills.push(`<span class="pill ${cls}">${esc(lbl)}</span>`);
        }
        if (vx.length && (isVoxelPlan || !pills.length)) {
          const vScore = scoreTargetAcrossSuite(targetObj, vx);
          const vLbl = vScore.isRef
            ? `3D Voxels: ${vx.length}/${vx.length} Ref`
            : `Voxel: ${vScore.totalPassModes}/${vScore.totalModes} pass`;
          const vCls = vScore.isRef ? "pill-ref" : (vScore.totalPassModes > 0 ? "pill-pass" : (vScore.totalRenderedModes > 0 ? "pill-warn" : "pill-fail"));
          pills.push(`<span class="pill ${vCls}">${esc(vLbl)}</span>`);
        }
      }

      return `<tr class="row-clickable ${idx >= 12 ? "recent-extra" : ""}" data-nav="${esc(runHash)}" ${idx >= 12 ? "hidden" : ""}>
        <td class="num" style="white-space:nowrap">
          <div style="display:flex;align-items:center;justify-content:flex-end;gap:6px">
            ${isFresh ? `<span class="pill pill-pass" style="font-size:10px;padding:1px 6px">NEW</span>` : ""}
            <span class="mono" style="font-size:12px">${esc(r.started)}</span>
          </div>
        </td>
        <td style="max-width:270px">
          <div class="model-cell">
            <span class="model-cell-title" style="white-space:normal">${esc(r.model_name)}</span>
            <span class="model-cell-id">${r.family_slug ? `<a href="#/models/${encodeURIComponent(r.family_slug)}" onclick="event.stopPropagation()">${esc(r.family || r.target)}</a> &middot; ` : ""}<span>${esc(r.target)}</span></span>
          </div>
        </td>
        <td>${wtBadge(r.weights || (targetObj && targetObj.weights))}</td>
        <td class="num">${wtSizeCell(r.weights || (targetObj && targetObj.weights))}</td>
        <td class="num">${diskSizeCell(r.weights || (targetObj && targetObj.weights))}</td>
        <td>${hwBadge({ hw_key: r.hw_key, hw_short: r.hw_short })}</td>
        <td style="white-space:nowrap"><span class="pill">${esc(r.plan)}</span> <span class="pill ${stCls}">${esc(r.status || "done")}</span></td>
        <td><div class="suite-pills">${pills.join("") || `<span class="delta-neu">-</span>`}</div></td>
        <td class="num" onclick="event.stopPropagation()">
          <div style="display:inline-flex;gap:5px;align-items:center">
            ${quickGameUrl ? `<a class="btn btn-primary btn-sm" style="padding:3px 8px;font-size:11px" href="${esc(quickGameUrl)}" target="_blank" rel="noopener">&#9654; Play</a>` : ""}
            ${recipeBtn(r.recipe_url, r.recipe_repo, "Recipe")}
            ${r.has_logic_transcripts ? `<a class="btn btn-sm" style="padding:3px 8px;font-size:11px" href="#/logic/${encodeURIComponent(r.target)}">CoT</a>` : ""}
            <button type="button" class="icon-copy-btn" data-copy-link="${esc(runClean)}" title="Copy external link to this run">${LINK_SVG} Link</button>
          </div>
        </td>
      </tr>`;
    }

    const hwSummaryRows = Object.entries(m.hw_counts)
      .sort((a, b) => b[1] - a[1])
      .map(([hk, cnt]) => {
        const runsForHw = d.targets.filter((t) => t.hw_key === hk).reduce((s, t) => s + t.runs_count, 0);
        return {
          label: C.hwLabel(hk),
          value: runsForHw,
          valueText: `${runsForHw} ${runsForHw === 1 ? "run" : "runs"}`,
          deltaText: `${cnt} ${cnt === 1 ? "target" : "targets"}`,
          hw_key: hk,
          tooltip: `<div class="tt-title">${esc(C.hwLabel(hk))}</div>
                    <div class="tt-row"><span>Targets</span><strong>${cnt}</strong></div>
                    <div class="tt-row"><span>Recorded runs</span><strong>${runsForHw}</strong></div>`,
        };
      });

    app.innerHTML = `<div class="view-enter">
      <section class="hero">
        <div class="hero-top">
          <span class="hero-eyebrow"><span class="live-dot"></span> Live Ledger &middot; ${esc(m.date_min)} to ${esc(m.date_max)}</span>
          <span class="hero-meta">Rendered ${esc(d.generated_utc)} &middot; ${m.total_targets} targets &middot; ${m.total_runs} runs</span>
        </div>
        <h1>Measured Local Inference, Across Every Recipe and Machine.</h1>
        <p class="hero-lead">
          Every decode ruler, cold prefill curve, speculative drafting round, quality benchmark suite, OCR page check,
          speech synthesis test, and 262k-token agentic session recorded by <code>recipe-harness</code> across
          Apple M5 Ultra, NVIDIA RTX 5090, 1x-4x DGX Spark (RoCE), and desktop GPUs.
        </p>
        <div class="hero-actions">
          <a href="#/models" class="btn btn-primary">Browse Models (${(d.models || []).length})</a>
          <a href="#/modalities/demos" class="btn">Live WebGL2 Demos</a>
          <a href="#/modalities/image" class="btn">Image Benchmark Gallery</a>
          <a href="#/logic" class="btn">10-Question Logic Gate</a>
          <a href="#/recipes" class="btn">Published Recipes (${(d.recipes || []).length})</a>
          <a href="#/leaderboard" class="btn">Master Leaderboard</a>
          <a href="#/quant" class="btn">Quantization Showdowns</a>
        </div>
      </section>

      <section class="kpi-grid">
        <div class="kpi-card clickable" onclick="location.hash='#/models'">
          <span class="kpi-label">Tested Models</span>
          <span class="kpi-value">${(d.models || []).length}<span class="kpi-unit">models</span></span>
          <span class="kpi-sub">${m.total_targets} configs &middot; ${m.total_runs} runs</span>
        </div>
        <div class="kpi-card clickable" data-go="${esc(rec.peak_c1 ? rec.peak_c1.target : "")}">
          <span class="kpi-label">Peak 1-Stream Decode</span>
          <span class="kpi-value" style="color:var(--c-5090)">${rec.peak_c1 ? fmt(rec.peak_c1.value, 1) : "-"}<span class="kpi-unit">tok/s</span></span>
          <span class="kpi-sub">${esc(rec.peak_c1 ? rec.peak_c1.model : "")}</span>
        </div>
        <div class="kpi-card clickable" data-go="${esc(rec.peak_agg ? rec.peak_agg.target : "")}">
          <span class="kpi-label">Peak Aggregate</span>
          <span class="kpi-value" style="color:var(--c-m5)">${rec.peak_agg ? fmt(rec.peak_agg.value, 1) : "-"}<span class="kpi-unit">tok/s</span></span>
          <span class="kpi-sub">${rec.peak_agg ? `c=${rec.peak_agg.streams} &middot; ${esc(rec.peak_agg.model)}` : ""}</span>
        </div>
        <div class="kpi-card clickable" data-go="${esc(rec.peak_prefill ? rec.peak_prefill.target : "")}">
          <span class="kpi-label">Peak Cold Prefill</span>
          <span class="kpi-value" style="color:var(--c-spark)">${rec.peak_prefill ? fmt(rec.peak_prefill.value, 0) : "-"}<span class="kpi-unit">tok/s</span></span>
          <span class="kpi-sub">${esc(rec.peak_prefill ? rec.peak_prefill.model : "")}</span>
        </div>
        <div class="kpi-card clickable" data-go="${esc(rec.peak_draft ? rec.peak_draft.target : "")}">
          <span class="kpi-label">Peak Speculative Gain</span>
          <span class="kpi-value" style="color:var(--c-draft)">${rec.peak_draft ? fmt(rec.peak_draft.value, 2) : "-"}<span class="kpi-unit">tok/rnd</span></span>
          <span class="kpi-sub">${rec.peak_draft ? `${Math.round((rec.peak_draft.accept_rate || 0) * 100)}% accept &middot; ${esc(rec.peak_draft.target)}` : ""}</span>
        </div>
        <div class="kpi-card clickable" data-go="${esc(rec.peak_speech ? rec.peak_speech.target : "")}">
          <span class="kpi-label">Peak Speech / OCR</span>
          <span class="kpi-value" style="color:var(--c-4090)">${rec.peak_speech ? fmt(rec.peak_speech.value, 1) : "-"}<span class="kpi-unit">x RT</span></span>
          <span class="kpi-sub">OCR peak ${rec.peak_ocr ? fmt(rec.peak_ocr.value, 0) + " tok/s" : ""} (RTX 5090)</span>
        </div>
      </section>

      ${recentRuns.length ? `
        <section class="card" style="margin-bottom:24px">
          <div class="card-header">
            <div>
              <h2 class="card-title" style="font-size:19px">Latest Benchmark Runs (Newest First)</h2>
              <p class="card-sub">Every newly pushed run appears here automatically. Click any row to jump directly to that run, or open <strong>CoT</strong> for side-by-side Before/After reasoning traces.</p>
            </div>
            <div style="display:flex;gap:8px;flex-wrap:wrap;align-items:center">
              <div class="seg-group" id="recent-mode-group">
                <button type="button" class="seg-btn ${state.recentMode === "targets" ? "active" : ""}" data-rmode="targets">Latest per Target</button>
                <button type="button" class="seg-btn ${state.recentMode === "all" ? "active" : ""}" data-rmode="all">All Recent Runs</button>
              </div>
              ${recentRuns.length > 12 ? `<button type="button" class="btn btn-sm" id="recent-toggle">Show all ${recentRuns.length}</button>` : ""}
              <a href="#/models" class="btn btn-sm btn-primary">All ${(d.models || []).length} Models &rarr;</a>
            </div>
          </div>
          <div class="table-wrap">
            <table class="data-table">
              <thead>
                <tr>
                  <th class="num">Measured</th>
                  <th>Model &amp; Run</th>
                  <th>Type</th>
                  <th class="num">Weights</th>
                  <th class="num">Disk</th>
                  <th>Hardware</th>
                  <th>Plan / Status</th>
                  <th>Headline Results</th>
                  <th class="num">Inspect / Share</th>
                </tr>
              </thead>
              <tbody>
                ${recentRuns.map((r, i) => renderRecentRunRow(r, i)).join("")}
              </tbody>
            </table>
          </div>
        </section>
      ` : ""}

      <div class="section-head">
        <div>
          <h2>Featured Milestones &amp; Flagship Targets</h2>
          <p>Click any spotlight card to inspect full rulers, speculative rounds, quality suites, and run history.</p>
        </div>
        <a href="#/leaderboard" class="btn btn-sm">View all ${m.total_targets} targets &rarr;</a>
      </div>

      <section class="grid-3" style="margin-bottom:24px">
        ${spotDefs
          .map((s) => {
            if (s.href) {
              return `<article class="spotlight-card" style="--spot-accent:${s.accent}" data-nav="${esc(s.href)}">
                <div class="spot-top">
                  <span class="spot-tag">${esc(s.tag)}</span>
                  ${s.badgeHtml || ""}
                </div>
                <h3 class="spot-title">${esc(s.title)}</h3>
                <div class="spot-metric">${esc(s.metric())}</div>
                <p class="spot-desc">${esc(s.desc())}</p>
                ${s.recipe_url ? `<div style="margin-top:8px">${recipePill(s.recipe_url, s.recipe_repo, s.recipe_repo)}</div>` : ""}
              </article>`;
            }
            const t = state.byId[s.id];
            const tw = t.weights;
            return `<article class="spotlight-card" style="--spot-accent:${s.accent}" data-go="${esc(t.target)}">
              <div class="spot-top">
                <span class="spot-tag">${esc(s.tag)}</span>
                ${hwBadge(t)}
              </div>
              <h3 class="spot-title">${esc(t.model_name)}</h3>
              <div class="spot-metric">${esc(s.metric(t))}</div>
              <p class="spot-desc">${esc(s.desc(t))}</p>
              ${tw ? `<div style="display:flex;gap:5px;flex-wrap:wrap;margin-top:8px">${wtInlineSummary(tw)}</div>` : ""}
              ${t.recipe_url ? `<div style="margin-top:8px">${recipePill(t.recipe_url, t.recipe_repo, t.recipe_repo)}</div>` : ""}
            </article>`;
          })
          .join("")}
      </section>

      <section class="grid-2">
        <div class="card">
          <div class="card-header">
            <div>
              <h3 class="card-title">Speed vs Quality Pareto Frontier</h3>
              <p class="card-sub">Targets with both decode rulers and quality suite scores. Dashed line traces the Pareto frontier; click any point to inspect.</p>
            </div>
            <div style="display:flex;gap:8px;flex-wrap:wrap">
              <select class="select" id="pareto-x" aria-label="Speed metric">
                <option value="c1_code" ${state.paretoX === "c1_code" ? "selected" : ""}>1-Stream Code (tok/s)</option>
                <option value="c1_avg" ${state.paretoX === "c1_avg" ? "selected" : ""}>1-Stream Avg (tok/s)</option>
                <option value="peak_agg" ${state.paretoX === "peak_agg" ? "selected" : ""}>Peak Aggregate (tok/s)</option>
              </select>
              <select class="select" id="pareto-y" aria-label="Quality metric">
                <option value="composite" ${state.paretoY === "composite" ? "selected" : ""}>Composite Quality (%)</option>
                <option value="gsm8k" ${state.paretoY === "gsm8k" ? "selected" : ""}>GSM8K (%)</option>
                <option value="humaneval" ${state.paretoY === "humaneval" ? "selected" : ""}>HumanEval (%)</option>
                <option value="ifeval" ${state.paretoY === "ifeval" ? "selected" : ""}>IFEval (%)</option>
                <option value="mmlu" ${state.paretoY === "mmlu" ? "selected" : ""}>MMLU (%)</option>
                <option value="math500" ${state.paretoY === "math500" ? "selected" : ""}>MATH-500 (%)</option>
              </select>
            </div>
          </div>
          <div class="chart-box" id="pareto-chart"></div>
          <div class="chart-legend" id="pareto-legend"></div>
        </div>

        <div style="display:flex;flex-direction:column;gap:18px">
          <div class="card" style="margin-bottom:0">
            <div class="card-header" style="margin-bottom:10px">
              <div>
                <h3 class="card-title">Ledger Run Cadence</h3>
                <p class="card-sub">${m.total_runs} recorded runs across ${d.activity.length} active benchmark days, stacked by hardware platform.</p>
              </div>
            </div>
            <div class="chart-box" id="activity-chart"></div>
          </div>

          <div class="card" style="margin-bottom:0">
            <div class="card-header" style="margin-bottom:8px">
              <div>
                <h3 class="card-title">Hardware Fleet Distribution</h3>
                <p class="card-sub">Total harness runs and distinct targets per machine class.</p>
              </div>
            </div>
            <div class="chart-box" id="fleet-bars"></div>
          </div>
        </div>
      </section>
    </div>`;

    app.querySelectorAll("[data-go]").forEach((el) => {
      if (!el.dataset.go) return;
      el.addEventListener("click", () => openTarget(el.dataset.go));
    });
    app.querySelectorAll("[data-nav]").forEach((el) => {
      if (!el.dataset.nav) return;
      el.addEventListener("click", () => navigate(el.dataset.nav));
    });
    const recBtn = document.getElementById("recent-toggle");
    if (recBtn) {
      recBtn.addEventListener("click", () => {
        const extras = app.querySelectorAll(".recent-extra");
        const expanding = extras.length && extras[0].hidden;
        extras.forEach((tr) => { tr.hidden = !expanding; });
        recBtn.textContent = expanding ? "Show fewer" : `Show all ${recentRuns.length}`;
      });
    }
    app.querySelectorAll("#recent-mode-group [data-rmode]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const mode = btn.dataset.rmode;
        if (mode && mode !== state.recentMode) {
          state.recentMode = mode;
          renderOverview(app);
        }
      });
    });
    bindCopyButtons(app);

    C.activityTimeline(document.getElementById("activity-chart"), d.activity);
    C.horizontalBars(document.getElementById("fleet-bars"), hwSummaryRows, {
      labelW: 165,
      rightW: 150,
      rowH: 28,
      width: 640,
      ariaLabel: "Runs by hardware platform",
    });

    function redrawPareto() {
      const xLabels = {
        c1_code: ["1-Stream Code Decode (tok/s)", "1-Stream Code"],
        c1_avg: ["1-Stream Phase Average (tok/s)", "1-Stream Avg"],
        peak_agg: ["Peak Aggregate Decode (tok/s)", "Peak Aggregate"],
      };
      const yLabels = {
        composite: ["Composite Quality Score (%)", "Composite"],
        gsm8k: ["GSM8K Accuracy (%)", "GSM8K"],
        humaneval: ["HumanEval Pass@1 (%)", "HumanEval"],
        ifeval: ["IFEval Strict (%)", "IFEval"],
        mmlu: ["MMLU Accuracy (%)", "MMLU"],
        math500: ["MATH-500 Accuracy (%)", "MATH-500"],
      };

      const pts = [];
      const hwPresent = new Set();
      for (const t of d.targets) {
        if (t.experimental || t.modality !== "llm") continue;
        let x = null;
        if (state.paretoX === "c1_code") x = primarySpeed(t, "code");
        else if (state.paretoX === "c1_avg") x = primarySpeed(t, "avg");
        else x = peakAggSpeed(t, "max");
        const y = qualityVal(t, state.paretoY);
        if (x === null || y === null) continue;
        hwPresent.add(t.hw_key);
        if (state.paretoHwHidden.has(t.hw_key)) continue;
        const sc = state.paretoY === "composite" ? `${t.composite_n} suites` : `${t.suite_off[state.paretoY].passed}/${t.suite_off[state.paretoY].cases}`;
        pts.push({
          target: t.target,
          label: t.model_name,
          shortLabel: t.target,
          hw_key: t.hw_key,
          hw_short: t.hw_short,
          x,
          y,
          yDetail: sc,
        });
      }

      C.paretoScatter(document.getElementById("pareto-chart"), pts, {
        xLabel: xLabels[state.paretoX][0],
        xShort: xLabels[state.paretoX][1],
        yLabel: yLabels[state.paretoY][0],
        yShort: yLabels[state.paretoY][1],
        onSelect: openTarget,
      });

      const leg = document.getElementById("pareto-legend");
      leg.innerHTML = Array.from(hwPresent)
        .map((hk) => {
          const dim = state.paretoHwHidden.has(hk);
          return `<span class="legend-item ${dim ? "dimmed" : ""}" data-hk="${esc(hk)}">
            <span class="legend-swatch" style="background:${C.hwColor(hk)}"></span>${esc(C.hwLabel(hk))}
          </span>`;
        })
        .join("");
      leg.querySelectorAll("[data-hk]").forEach((el) => {
        el.addEventListener("click", () => {
          const hk = el.dataset.hk;
          if (state.paretoHwHidden.has(hk)) state.paretoHwHidden.delete(hk);
          else state.paretoHwHidden.add(hk);
          redrawPareto();
        });
      });
    }

    document.getElementById("pareto-x").addEventListener("change", (e) => {
      state.paretoX = e.target.value;
      redrawPareto();
    });
    document.getElementById("pareto-y").addEventListener("change", (e) => {
      state.paretoY = e.target.value;
      redrawPareto();
    });
    redrawPareto();
  }

  /* VIEW 2: MASTER LEADERBOARD */

  function renderLeaderboard(app) {
    const d = state.data;
    const hwOpts = [
      ["all", "All Hardware"],
      ["m5", "Apple M5 Ultra"],
      ["rtx-5090", "RTX 5090"],
      ["dgx-spark-x4", "4x DGX Spark"],
      ["dgx-spark-x2", "2x DGX Spark"],
      ["other-gpu", "4090 / 4080S / GB10"],
    ];
    const modOpts = [
      ["all", "All Modalities"],
      ["llm", "LLM / Vision"],
      ["ocr", "OCR"],
      ["speech", "Speech"],
      ["music", "Music"],
      ["image", "Image"],
      ["agentic", "Agentic"],
      ["prefill", "Prefill"],
    ];

    app.innerHTML = `<div class="view-enter">
      <div class="section-head" style="margin-top:0">
        <div>
          <h2>Master Benchmark Leaderboard</h2>
          <p>Every model and hardware target tracked in <code>stats/*.json</code>. Check up to 4 rows to compare side-by-side, or click any row for its full dossier.</p>
        </div>
        <span class="pill" id="lb-count-pill"></span>
      </div>

      <div class="card" style="padding:16px 18px;margin-bottom:16px">
        <div class="control-bar" style="margin-bottom:10px">
          <input type="search" class="input input-search" id="lb-q" placeholder="Filter by model, target ID, engine, quant, or hardware..." value="${esc(state.lbQuery)}">
          <select class="select" id="lb-cap" aria-label="Capability filter">
            <option value="all" ${state.lbCap === "all" ? "selected" : ""}>All Capabilities</option>
            <option value="suite" ${state.lbCap === "suite" ? "selected" : ""}>Has Quality Suite</option>
            <option value="drafts" ${state.lbCap === "drafts" ? "selected" : ""}>Has Speculative Rounds</option>
            <option value="prefill" ${state.lbCap === "prefill" ? "selected" : ""}>Has Prefill Curve</option>
            <option value="vision" ${state.lbCap === "vision" ? "selected" : ""}>Vision Enabled</option>
          </select>
          <select class="select" id="lb-phase" aria-label="Ruler phase">
            <option value="code" ${state.lbPhase === "code" ? "selected" : ""}>Phase: Code</option>
            <option value="avg" ${state.lbPhase === "avg" ? "selected" : ""}>Phase: 4-Phase Avg</option>
            <option value="prose" ${state.lbPhase === "prose" ? "selected" : ""}>Phase: Prose</option>
            <option value="structured" ${state.lbPhase === "structured" ? "selected" : ""}>Phase: Structured</option>
            <option value="list" ${state.lbPhase === "list" ? "selected" : ""}>Phase: List</option>
          </select>
          <button type="button" class="btn btn-sm ${state.lbSortKey === "date" ? "btn-primary" : ""}" id="lb-newest-btn">Newest First</button>
          <label class="check-toggle">
            <input type="checkbox" id="lb-exp" ${state.lbShowExp ? "checked" : ""}>
            Show early experiment snapshots (5)
          </label>
        </div>
        <div class="control-bar" style="margin-bottom:0">
          <div class="seg-group" id="lb-hw-group">
            ${hwOpts.map(([k, l]) => `<button type="button" class="seg-btn ${state.lbHw === k ? "active" : ""}" data-hw="${k}">${l}</button>`).join("")}
          </div>
          <div class="seg-group" id="lb-mod-group">
            ${modOpts.map(([k, l]) => `<button type="button" class="seg-btn ${state.lbModality === k ? "active" : ""}" data-mod="${k}">${l}</button>`).join("")}
          </div>
        </div>
      </div>

      <div class="table-wrap" id="lb-table-wrap"></div>
    </div>`;

    function filteredRows() {
      const q = state.lbQuery.trim().toLowerCase();
      return d.targets.filter((t) => {
        if (!state.lbShowExp && t.experimental) return false;
        if (state.lbHw === "m5" && !t.hw_key.startsWith("m5")) return false;
        if (state.lbHw === "rtx-5090" && t.hw_key !== "rtx-5090") return false;
        if (state.lbHw === "dgx-spark-x4" && t.hw_key !== "dgx-spark-x4") return false;
        if (state.lbHw === "dgx-spark-x2" && t.hw_key !== "dgx-spark-x2") return false;
        if (state.lbHw === "other-gpu" && !["rtx-4090", "rtx-4080", "gb10-1x"].includes(t.hw_key)) return false;
        if (state.lbModality !== "all" && t.modality !== state.lbModality) return false;
        if (state.lbCap === "suite" && Object.keys(t.suite_off || {}).length === 0) return false;
        if (state.lbCap === "drafts" && !t.rounds_c1 && !t.speculative) return false;
        if (state.lbCap === "prefill" && !(t.prefill_off && t.prefill_off.length)) return false;
        if (state.lbCap === "vision" && !(t.served && t.served.vision) && !(t.vision && !t.vision.skipped) && !(t.suite_off && t.suite_off.vision && t.suite_off.vision.passed > 0)) return false;
        if (q) {
          const w = t.weights || {};
          const hay = `${t.target} ${t.model_name} ${t.hardware} ${t.engine} ${t.family} ${t.description} ${t.recipe_repo || ""} ${w.type || ""} ${w.type_short || ""} ${w.params || ""}`.toLowerCase();
          if (!hay.includes(q)) return false;
        }
        return true;
      });
    }

    function sortVal(t, key) {
      switch (key) {
        case "model": return (t.model_name || "").toLowerCase();
        case "wtype": return ((t.weights && t.weights.type_short) || "").toLowerCase();
        case "weights": return t.weights && t.weights.weight_gib !== null && t.weights.weight_gib !== undefined ? Number(t.weights.weight_gib) : -1;
        case "disk": return t.weights && t.weights.disk_gib !== null && t.weights.disk_gib !== undefined ? Number(t.weights.disk_gib) : -1;
        case "hw": return (t.hw_short || "").toLowerCase();
        case "c1": return primarySpeed(t, state.lbPhase) ?? (t.speech && t.speech.peak_rt ? t.speech.peak_rt : (t.speculative && t.speculative.drafted_tps ? t.speculative.drafted_tps : (t.logic ? (logicTps(t.logic.off) ?? logicTps(t.logic.thinking) ?? -1) : -1)));
        case "agg": return peakAggSpeed(t, state.lbPhase) ?? (t.speech && t.speech.peak_conc_rt ? t.speech.peak_conc_rt : -1);
        case "ttft": return t.ruler && t.ruler.c1 && t.ruler.c1.ttft_min !== null ? t.ruler.c1.ttft_min : 999;
        case "draft": return t.rounds_c1 ? (t.rounds_c1.tokens_a_round || 0) : (t.speculative && t.speculative.speedup ? t.speculative.speedup : -1);
        case "quality": return t.composite_quality ?? -1;
        case "runs": return t.runs_count;
        case "date": return t.last_started || t.last_date || "";
        default: return 0;
      }
    }

    function drawTable() {
      const rows = filteredRows();
      const dir = state.lbSortDir === "asc" ? 1 : -1;
      rows.sort((a, b) => {
        const av = sortVal(a, state.lbSortKey);
        const bv = sortVal(b, state.lbSortKey);
        if (typeof av === "string") return av.localeCompare(bv) * dir;
        return (av - bv) * dir;
      });

      document.getElementById("lb-count-pill").textContent = `${rows.length} of ${d.targets.length} targets`;

      const maxC1 = Math.max(...rows.map((t) => primarySpeed(t, state.lbPhase) || 0), 1);
      const maxAgg = Math.max(...rows.map((t) => peakAggSpeed(t, state.lbPhase) || 0), 1);

      const th = (key, label, isNum) => {
        const sorted = state.lbSortKey === key;
        const arrow = sorted ? (state.lbSortDir === "asc" ? " &uarr;" : " &darr;") : "";
        return `<th class="sortable ${isNum ? "num" : ""} ${sorted ? "sorted" : ""}" data-sort="${key}">${label}${arrow}</th>`;
      };

      const body = rows
        .map((t) => {
          const checked = state.compareIds.includes(t.target) ? "checked" : "";
          const c1 = primarySpeed(t, state.lbPhase);
          const agg = peakAggSpeed(t, state.lbPhase);
          const topC = t.ruler ? t.ruler.max_streams : null;
          const ttft1 = t.ruler && t.ruler.c1 && t.ruler.c1.ttft_min !== null ? t.ruler.c1.ttft_min : null;
          const ctx = ctxFmt(t.served && t.served.context_length);

          // Special display for Speech / OCR / Agentic cells
          let c1Cell = `<span class="delta-neu">-</span>`;
          let aggCell = `<span class="delta-neu">-</span>`;
          let ttftCell = `<span class="delta-neu">-</span>`;

          if (t.modality === "music" && t.music) {
            c1Cell = `<span class="mono" style="color:var(--c-m5);font-weight:600">${fmt(t.music.peak_rt, 2)}x RT</span>`;
            aggCell = t.music.best_ms
              ? `<span class="mono" style="font-weight:600">${fmt(t.music.best_ms, 1)} ms</span> <span class="pill">25 Hz</span>`
              : "-";
            ttftCell = t.music.ws_ttff_s !== null && t.music.ws_ttff_s !== undefined ? `${fmt(t.music.ws_ttff_s, 2)} s` : "-";
          } else if (t.modality === "speech" && t.speech) {
            c1Cell = `<span class="mono" style="color:var(--c-draft);font-weight:600">${fmt(t.speech.peak_rt, 1)}x RT</span>`;
            aggCell = t.speech.peak_conc_rt
              ? `<span class="mono" style="font-weight:600">${fmt(t.speech.peak_conc_rt, 1)}x RT</span> <span class="pill">4x</span>`
              : `<span class="delta-neu">-</span>`;
            ttftCell = t.speech.best_ttfb !== null ? `${fmt(t.speech.best_ttfb, 2)} s` : "-";
          } else if (t.modality === "ocr" && t.ocr) {
            const pct = Math.min(100, (t.ocr.decode_max / maxC1) * 100);
            c1Cell = `<div class="inline-bar-cell">
              <span>${fmt(t.ocr.decode_max, 0)} <span style="color:var(--ink-muted);font-size:11px">tok/s</span></span>
              <div class="inline-bar-track"><div class="inline-bar-fill" style="width:${pct}%;background:${C.hwColor(t.hw_key)}"></div></div>
            </div>`;
            aggCell = t.ocr.conc_max ? `${fmt(t.ocr.conc_max, 0)} <span class="pill">2x</span>` : `<span class="delta-neu">-</span>`;
            ttftCell = t.ocr.ttft_min !== null ? `${fmt(t.ocr.ttft_min, 2)} s` : "-";
          } else if (t.modality === "video" && t.videos) {
            c1Cell = `<span class="mono" style="color:${C.hwColor(t.hw_key)};font-weight:600">${fmt(t.videos.base_s, 2)} s</span>`;
            aggCell = t.videos.demo_s
              ? `<span class="mono" style="font-weight:600">${fmt(t.videos.demo_s, 2)} s</span> <span class="pill">demo</span>`
              : `<span class="delta-neu">-</span>`;
            ttftCell = t.videos.base_label || "512x320 25f";
          } else if (t.modality === "image" && t.images) {
            c1Cell = `<span class="mono" style="color:var(--c-m5);font-weight:600">${fmt(t.images.euler_50_s, 2)} s</span>`;
            aggCell = t.images.best_1024_s && t.images.best_1024_s < t.images.euler_50_s
              ? `<span class="mono" style="font-weight:600">${fmt(t.images.best_1024_s, 2)} s</span> <span class="pill">fast</span>`
              : `<span class="delta-neu">-</span>`;
            ttftCell = t.images.s_per_step ? `${fmt(t.images.s_per_step, 3)} s/step` : "-";
          } else if (t.modality === "agentic" && t.agentic && t.agentic.length) {
            const best = t.agentic[t.agentic.length - 1];
            c1Cell = `<span class="pill pill-pass">${best.peak_prompt ? Math.round(best.peak_prompt / 1000) + "k ctx" : "agentic"}</span>`;
            aggCell = best.seconds ? `${fmt(best.seconds, 0)} s` : "-";
          } else if (t.modality === "prefill" && t.prefill_off && t.prefill_off.length) {
            const pk = Math.max(...t.prefill_off.map((p) => p.tps));
            c1Cell = `<span class="pill pill-info">${fmt(pk, 0)} prefill</span>`;
          } else {
            if (c1 !== null) {
              const pct = Math.min(100, (c1 / maxC1) * 100);
              c1Cell = `<div class="inline-bar-cell">
                <span>${fmt(c1, 1)}</span>
                <div class="inline-bar-track"><div class="inline-bar-fill" style="width:${pct}%;background:${C.hwColor(t.hw_key)}"></div></div>
              </div>`;
            } else if (t.speculative && t.speculative.drafted_tps) {
              const stps = t.speculative.drafted_tps;
              const pct = Math.min(100, (stps / maxC1) * 100);
              c1Cell = `<div class="inline-bar-cell">
                <span>${fmt(stps, 1)} <span class="pill">spec</span></span>
                <div class="inline-bar-track"><div class="inline-bar-fill" style="width:${pct}%;background:${C.hwColor(t.hw_key)}"></div></div>
              </div>`;
            } else if (t.logic && (logicTps(t.logic.off) || logicTps(t.logic.thinking))) {
              const ltps = logicTps(t.logic.off) ?? logicTps(t.logic.thinking);
              const pct = Math.min(100, (ltps / maxC1) * 100);
              c1Cell = `<div class="inline-bar-cell">
                <span>${fmt(ltps, 1)} <span class="pill">logic</span></span>
                <div class="inline-bar-track"><div class="inline-bar-fill" style="width:${pct}%;background:${C.hwColor(t.hw_key)}"></div></div>
              </div>`;
            }
            if (agg !== null && topC && topC > 1) {
              const pct = Math.min(100, (agg / maxAgg) * 100);
              aggCell = `<div class="inline-bar-cell">
                <span>${fmt(agg, 1)} <span class="pill">c=${topC}</span></span>
                <div class="inline-bar-track"><div class="inline-bar-fill" style="width:${pct}%;background:${C.hwColor(t.hw_key)}"></div></div>
              </div>`;
            }
            if (ttft1 !== null) ttftCell = `${fmt(ttft1, 2)} s`;
          }

          // Speculative rounds cell
          let draftCell = `<span class="delta-neu">-</span>`;
          if (t.rounds_c1 && t.rounds_c1.tokens_a_round) {
            const acc = t.rounds_c1.accept_rate !== null && t.rounds_c1.accept_rate !== undefined
              ? `${Math.round(t.rounds_c1.accept_rate * 100)}%`
              : "";
            draftCell = `<span class="pill pill-draft">${fmt(t.rounds_c1.tokens_a_round, 2)}/rnd${acc ? " &middot; " + acc : ""}</span>`;
          } else if (t.speculative && t.speculative.speedup) {
            draftCell = `<span class="pill pill-draft">${fmt(t.speculative.speedup, 2)}x spec</span>`;
          }

          // Quality / Modality headline pills
          let qualCell = "";
          if (t.modality === "music" && t.music) {
            qualCell = `<span class="pill ${t.music.ok ? "pill-pass" : "pill-fail"}">${t.music.cases_passed}/${t.music.cases_total} music</span>`;
          } else if (t.modality === "speech" && t.speech) {
            qualCell = `<span class="pill pill-pass">${t.speech.plans_passed}/${t.speech.plans_total} speech plans</span>`;
          } else if (t.modality === "ocr" && t.ocr) {
            qualCell = `<div class="suite-pills">
              ${t.ocr.sim_min ? `<span class="pill pill-pass">sim ${t.ocr.sim_min.toFixed(3)}-${t.ocr.sim_max.toFixed(3)}</span>` : ""}
              ${t.ocr.text_exact !== undefined ? `<span class="pill">text ${t.ocr.text_exact}/${t.ocr.text_cases}</span>` : ""}
            </div>`;
          } else if (t.modality === "video" && t.videos) {
            qualCell = `<span class="pill ${t.videos.ok ? "pill-pass" : "pill-fail"}">${t.videos.cases_passed}/${t.videos.cases_total} videos</span>`;
          } else if (t.modality === "image" && t.images) {
            qualCell = `<span class="pill ${t.images.ok ? "pill-pass" : "pill-fail"}">${t.images.cases_passed}/${t.images.cases_total} images</span>`;
          } else if (t.modality === "agentic" && t.agentic && t.agentic.length) {
            const passed = t.agentic.filter((a) => a.ok).length;
            qualCell = `<span class="pill ${passed === t.agentic.length ? "pill-pass" : "pill-warn"}">${passed}/${t.agentic.length} sessions pass</span>`;
          } else {
            const sc = t.suite_off || {};
            const pills = [];
            if (t.logic && (t.logic.off || t.logic.thinking)) {
              const lo = t.logic.off;
              const lt = t.logic.thinking;
              const txt = lo && lt
                ? `logic ${lo.right}/${lo.n} -> ${lt.right}/${lt.n}`
                : lt ? `logic think ${lt.right}/${lt.n}` : `logic off ${lo.right}/${lo.n}`;
              pills.push(`<span class="pill pill-draft">${esc(txt)}</span>`);
            }
            if (t.vision && !t.vision.skipped && t.vision.n) {
              pills.push(`<span class="pill ${t.vision.right === t.vision.n ? "pill-pass" : "pill-warn"}">vis ${t.vision.right}/${t.vision.n}</span>`);
            }
            if (t.voxel) {
              pills.push(`<span class="pill ${t.voxel.ok ? "pill-pass" : "pill-fail"}" title="${esc(t.voxel.scene_title || t.voxel.scene_id || "3D voxel")}: ${t.voxel.max_angle_zfight_px || 0}px z-fight">voxel ${t.voxel.ok ? "PASS" : "FAIL"}</span>`);
            }
            const shDemos = getTargetGpuShaders(t);
            const gmDemos = getTargetGames(t);
            if (gmDemos.length) {
              const gOk = gmDemos.some((dm) => dm && dm.ok);
              pills.push(`<span class="pill ${gOk ? "pill-pass" : "pill-warn"}" title="Torchlight Depths: Self-Playing 3D Isometric Game Benchmark">Torchlight ${gOk ? "PASS" : "Live"}</span>`);
            }
            if (shDemos.length) {
              const dOk = shDemos.filter((dm) => dm && dm.ok).length;
              pills.push(`<span class="pill ${dOk === shDemos.length ? "pill-pass" : "pill-warn"}" title="Real-Time WebGL2 GPU Shaders & Graphics Benchmarks">${dOk}/${shDemos.length} gpu demos</span>`);
            }
            if (t.composite_quality !== null) {
              pills.push(`<span class="pill pill-pass" title="Average across ${t.composite_n} core benchmarks">avg ${fmt(t.composite_quality, 1)}%</span>`);
            }
            for (const bk of ["gsm8k", "humaneval", "ifeval", "math500", "tools"]) {
              if (sc[bk]) {
                pills.push(`<span class="pill">${bk} ${sc[bk].passed}/${sc[bk].cases}</span>`);
              }
            }
            qualCell = pills.length ? `<div class="suite-pills">${pills.slice(0, 4).join("")}</div>` : `<span class="delta-neu">-</span>`;
          }

          return `<tr class="row-clickable" data-tid="${esc(t.target)}">
            <td style="width:32px" onclick="event.stopPropagation()">
              <input type="checkbox" class="cmp-check" data-tid="${esc(t.target)}" ${checked} aria-label="Select ${esc(t.target)} for comparison">
            </td>
            <td>
              <div class="model-cell">
                <span class="model-cell-title">${esc(t.model_name)}</span>
                <span class="model-cell-id">
                  <span>${esc(t.target)}</span>
                  ${recipePill(t.recipe_url, t.recipe_repo, "recipe")}
                  ${ctx ? `<span class="pill">${esc(ctx)}</span>` : ""}
                  ${t.modality !== "llm" ? `<span class="pill pill-info">${esc(t.modality)}</span>` : ""}
                  ${t.experimental ? `<span class="pill pill-warn">exp</span>` : ""}
                </span>
              </div>
            </td>
            <td>${wtBadge(t.weights)}</td>
            <td class="num">${wtSizeCell(t.weights)}</td>
            <td class="num">${diskSizeCell(t.weights)}</td>
            <td>${hwBadge(t)}</td>
            <td class="num">${c1Cell}</td>
            <td class="num">${aggCell}</td>
            <td class="num">${ttftCell}</td>
            <td class="num">${draftCell}</td>
            <td>${qualCell}</td>
            <td class="num">${t.runs_count}</td>
            <td class="num" style="color:var(--ink-muted)">${esc(t.last_date)}</td>
          </tr>`;
        })
        .join("");

      const wrap = document.getElementById("lb-table-wrap");
      wrap.innerHTML = `<table class="data-table">
        <thead>
          <tr>
            <th title="Compare">&#9744;</th>
            ${th("model", "Model &amp; Target", false)}
            ${th("wtype", "Type", false)}
            ${th("weights", "Weights", true)}
            ${th("disk", "Disk", true)}
            ${th("hw", "Hardware", false)}
            ${th("c1", `1-Stream (${esc(state.lbPhase)})`, true)}
            ${th("agg", "Peak Aggregate", true)}
            ${th("ttft", "TTFT", true)}
            ${th("draft", "Speculative", true)}
            ${th("quality", "Quality &amp; Suite", false)}
            ${th("runs", "Runs", true)}
            ${th("date", "Measured", true)}
          </tr>
        </thead>
        <tbody>${body || `<tr><td colspan="13" style="text-align:center;padding:32px;color:var(--ink-muted)">No targets match the active filters.</td></tr>`}</tbody>
      </table>`;

      wrap.querySelectorAll("th.sortable").forEach((el) => {
        el.addEventListener("click", () => {
          const k = el.dataset.sort;
          if (state.lbSortKey === k) {
            state.lbSortDir = state.lbSortDir === "desc" ? "asc" : "desc";
          } else {
            state.lbSortKey = k;
            state.lbSortDir = k === "model" || k === "hw" || k === "ttft" ? "asc" : "desc";
          }
          drawTable();
        });
      });

      wrap.querySelectorAll("tr.row-clickable").forEach((tr) => {
        tr.addEventListener("click", () => openTarget(tr.dataset.tid));
      });

      wrap.querySelectorAll(".cmp-check").forEach((cb) => {
        cb.addEventListener("change", () => {
          toggleCompare(cb.dataset.tid, cb.checked);
        });
      });
    }

    document.getElementById("lb-q").addEventListener("input", (e) => {
      state.lbQuery = e.target.value;
      drawTable();
    });
    document.getElementById("lb-cap").addEventListener("change", (e) => {
      state.lbCap = e.target.value;
      drawTable();
    });
    document.getElementById("lb-phase").addEventListener("change", (e) => {
      state.lbPhase = e.target.value;
      drawTable();
    });
    document.getElementById("lb-exp").addEventListener("change", (e) => {
      state.lbShowExp = e.target.checked;
      drawTable();
    });
    const newestBtn = document.getElementById("lb-newest-btn");
    if (newestBtn) {
      newestBtn.addEventListener("click", () => {
        state.lbSortKey = "date";
        state.lbSortDir = "desc";
        newestBtn.classList.add("btn-primary");
        drawTable();
      });
    }
    document.querySelectorAll("#lb-hw-group .seg-btn").forEach((btn) => {
      btn.addEventListener("click", () => {
        state.lbHw = btn.dataset.hw;
        document.querySelectorAll("#lb-hw-group .seg-btn").forEach((b) => b.classList.toggle("active", b === btn));
        drawTable();
      });
    });
    document.querySelectorAll("#lb-mod-group .seg-btn").forEach((btn) => {
      btn.addEventListener("click", () => {
        state.lbModality = btn.dataset.mod;
        document.querySelectorAll("#lb-mod-group .seg-btn").forEach((b) => b.classList.toggle("active", b === btn));
        drawTable();
      });
    });

    drawTable();
  }

  /* VIEW 3: CHARTS STUDIO */

  function renderCharts(app) {
    const d = state.data;

    const scalePresets = {
      "m5-heavy": {
        label: "M5 Ultra Multi-Stream",
        ids: ["ornith-15-122b-yarn1m-native-m5", "ornith-15-122b-native-m5", "qwen38-flashnext-mlx6bit-m5", "glm53-m5", "flint-40b-native-m5", "deepseek-v41-m5"],
      },
      "spark-16": {
        label: "2x DGX Spark (to c=16)",
        ids: ["qwen38-int4mixed", "glm53-exl3-sparks", "glm53-exl3-gb10-best", "glm53-exl3-gb10-port16", "minimax-m31-nvfp4mix-dense4-gb10x2", "minimax-m31-exl3-gb10x2"],
      },
      "ripple": {
        label: "Ripple-65B (to c=7)",
        ids: ["ripple-65b-m5", "ripple-65b-dflash2-m5", "ripple-65b-nvfp4-m5", "ripple-65b-nvfp4-dflash2-m5"],
      },
      "spark4b": {
        label: "Spark-X2.6-4B Cross-HW",
        ids: ["spark-x26-4b-5090", "spark-x26-4b-4090", "spark-x26-4b-8bit-m5", "spark-x26-4b-m5"],
      },
      "minimax": {
        label: "MiniMax-M3.1 Fleet",
        ids: ["minimax-m31-exl3-m5", "minimax-m31-mix256k-m5", "minimax-m31-mix34-m5", "minimax-m31-exl3-gb10x2", "minimax-m31-nvfp4mix-dense4-gb10x2"],
      },
    };

    app.innerHTML = `<div class="view-enter">
      <div class="section-head" style="margin-top:0">
        <div>
          <h2>Performance &amp; Scaling Charts Studio</h2>
          <p>Deep interactive visualizations for multi-stream decode scaling, long-context cold prefill, speculative drafting rounds, and quality benchmarks.</p>
        </div>
      </div>

      <div class="grid-2">
        <div class="card">
          <div class="card-header">
            <div>
              <h3 class="card-title">Multi-Stream Concurrency Scaling</h3>
              <p class="card-sub">Aggregate throughput, per-stream decode speed, and TTFT as concurrent streams scale up.</p>
            </div>
            <div style="display:flex;gap:8px;flex-wrap:wrap">
              <select class="select" id="sc-preset">
                ${Object.entries(scalePresets).map(([k, v]) => `<option value="${k}" ${state.scalePreset === k ? "selected" : ""}>${esc(v.label)}</option>`).join("")}
              </select>
              <select class="select" id="sc-metric">
                <option value="agg" ${state.scaleMetric === "agg" ? "selected" : ""}>Aggregate tok/s</option>
                <option value="per_stream" ${state.scaleMetric === "per_stream" ? "selected" : ""}>Per-Stream tok/s</option>
                <option value="ttft" ${state.scaleMetric === "ttft" ? "selected" : ""}>Max TTFT (s)</option>
              </select>
              <select class="select" id="sc-phase">
                <option value="code" ${state.scalePhase === "code" ? "selected" : ""}>Code</option>
                <option value="avg" ${state.scalePhase === "avg" ? "selected" : ""}>4-Phase Avg</option>
                <option value="prose" ${state.scalePhase === "prose" ? "selected" : ""}>Prose</option>
                <option value="list" ${state.scalePhase === "list" ? "selected" : ""}>List</option>
              </select>
            </div>
          </div>
          <div class="chart-box" id="scaling-chart"></div>
          <div class="chart-legend" id="scaling-legend"></div>
        </div>

        <div class="card">
          <div class="card-header">
            <div>
              <h3 class="card-title">Cold Prefill Throughput (2k to 245k Tokens)</h3>
              <p class="card-sub">Prompt ingestion throughput across log-spaced context lengths with zero prompt-cache reuse.</p>
            </div>
            <div style="display:flex;gap:8px;flex-wrap:wrap">
              <div class="seg-group" id="pf-mode">
                <button type="button" class="seg-btn ${state.prefillMode === "off" ? "active" : ""}" data-m="off">Thinking Off</button>
                <button type="button" class="seg-btn ${state.prefillMode === "thinking" ? "active" : ""}" data-m="thinking">Thinking On</button>
              </div>
              <select class="select" id="pf-hw">
                <option value="all" ${state.prefillHw === "all" ? "selected" : ""}>Top 10 Targets</option>
                <option value="m5" ${state.prefillHw === "m5" ? "selected" : ""}>M5 Ultra Only</option>
                <option value="gpu" ${state.prefillHw === "gpu" ? "selected" : ""}>NVIDIA GPUs</option>
              </select>
            </div>
          </div>
          <div class="chart-box" id="prefill-chart"></div>
          <div class="chart-legend" id="prefill-legend"></div>
        </div>
      </div>

      <div class="card">
        <div class="card-header">
          <div>
            <h3 class="card-title">Speculative Decoding Efficiency Lab</h3>
            <p class="card-sub">Engine-recorded round telemetry at 1 stream: draft acceptance rate vs tokens emitted per round. Bubble size scales with 1-stream decode tok/s.</p>
          </div>
        </div>
        <div class="grid-2">
          <div class="chart-box" id="spec-scatter"></div>
          <div class="chart-box" id="spec-bars"></div>
        </div>
      </div>

      <div class="card">
        <div class="card-header">
          <div>
            <h3 class="card-title">Quality Suite Benchmark Matrix</h3>
            <p class="card-sub">Thinking-off quality suite scores across every measured target. Click any benchmark column header to sort; click a model name to inspect.</p>
          </div>
        </div>
        <div class="heatmap-wrap" id="quality-heatmap"></div>
      </div>
    </div>`;

    /* Draw Scaling */
    function drawScaling() {
      const preset = scalePresets[state.scalePreset] || scalePresets["m5-heavy"];
      const series = [];
      preset.ids.forEach((id, idx) => {
        const t = state.byId[id];
        if (!t || !t.ruler || !t.ruler.scaling) return;
        const pts = t.ruler.scaling
          .map((row) => {
            let y = null;
            if (state.scaleMetric === "agg") y = getPhaseVal(row, state.scalePhase);
            else if (state.scaleMetric === "per_stream") {
              y = state.scalePhase === "avg" ? row.per_stream_avg : (row[state.scalePhase + "_ps"] ?? row.per_stream_avg);
            } else {
              y = row.ttft_max ?? row.ttft_min;
            }
            return { c: row.c, y, extra: row.ttft_max ? `TTFT ${fmt(row.ttft_min, 2)}-${fmt(row.ttft_max, 2)}s` : "" };
          })
          .filter((p) => p.y !== null && p.y !== undefined);
        if (pts.length) {
          series.push({
            target: t.target,
            label: t.target,
            color: C.SERIES_PALETTE[idx % C.SERIES_PALETTE.length],
            points: pts,
          });
        }
      });

      const yMeta = {
        agg: ["Aggregate Throughput (tok/s)", "tok/s", 0],
        per_stream: ["Per-Stream Decode (tok/s)", "tok/s", 1],
        ttft: ["Time to First Token (s)", "s", 2],
      }[state.scaleMetric];

      C.scalingCurves(document.getElementById("scaling-chart"), series, {
        yLabel: yMeta[0],
        unit: yMeta[1],
        dec: yMeta[2],
        onSelect: openTarget,
      });

      document.getElementById("scaling-legend").innerHTML = series
        .map((s) => `<span class="legend-item" data-go="${esc(s.target)}"><span class="legend-swatch" style="background:${s.color}"></span>${esc(s.label)}</span>`)
        .join("");
      document.querySelectorAll("#scaling-legend [data-go]").forEach((el) => el.addEventListener("click", () => openTarget(el.dataset.go)));
    }

    /* Draw Prefill */
    function drawPrefill() {
      const key = state.prefillMode === "thinking" ? "prefill_thinking" : "prefill_off";
      let list = d.targets.filter((t) => t[key] && t[key].length >= 1);
      if (state.prefillHw === "m5") list = list.filter((t) => t.hw_key.startsWith("m5"));
      else if (state.prefillHw === "gpu") list = list.filter((t) => !t.hw_key.startsWith("m5"));

      list.sort((a, b) => Math.max(...b[key].map((p) => p.tps)) - Math.max(...a[key].map((p) => p.tps)));
      const shown = list.slice(0, 10);
      const series = shown.map((t, idx) => ({
        target: t.target,
        label: `${t.target} (${t.hw_short})`,
        color: C.SERIES_PALETTE[idx % C.SERIES_PALETTE.length],
        points: t[key],
      }));

      C.prefillCurves(document.getElementById("prefill-chart"), series, { onSelect: openTarget });
      document.getElementById("prefill-legend").innerHTML = series
        .map((s) => `<span class="legend-item" data-go="${esc(s.target)}"><span class="legend-swatch" style="background:${s.color}"></span>${esc(s.target)}</span>`)
        .join("");
      document.querySelectorAll("#prefill-legend [data-go]").forEach((el) => el.addEventListener("click", () => openTarget(el.dataset.go)));
    }

    /* Draw Speculative Lab */
    const specItems = d.targets
      .filter((t) => t.rounds_c1 && t.rounds_c1.tokens_a_round && t.rounds_c1.accept_rate !== null && t.rounds_c1.accept_rate !== undefined)
      .map((t) => ({
        target: t.target,
        label: t.model_name,
        shortLabel: t.target,
        hw_key: t.hw_key,
        hw_short: t.hw_short,
        tokens_a_round: t.rounds_c1.tokens_a_round,
        drafts_a_round: t.rounds_c1.drafts_a_round,
        accept_pct: t.rounds_c1.accept_rate * 100,
        ms_a_round: t.rounds_c1.ms_a_round,
        c1_tps: primarySpeed(t, "code"),
      }))
      .sort((a, b) => b.tokens_a_round - a.tokens_a_round);

    C.speculativeScatter(document.getElementById("spec-scatter"), specItems, { onSelect: openTarget });
    C.horizontalBars(
      document.getElementById("spec-bars"),
      specItems.slice(0, 12).map((s) => ({
        target: s.target,
        label: s.shortLabel,
        value: s.tokens_a_round,
        valueText: `${fmt(s.tokens_a_round, 2)} tok/rnd`,
        deltaText: `${Math.round(s.accept_pct)}% acc`,
        deltaColor: "var(--c-draft)",
        hw_key: s.hw_key,
        tooltip: `<div class="tt-title">${esc(s.label)}</div>
                  <div class="tt-row"><span>Tokens / round</span><strong>${fmt(s.tokens_a_round, 2)}</strong></div>
                  <div class="tt-row"><span>Accept rate</span><strong>${fmt(s.accept_pct, 1)}%</strong></div>
                  <div class="tt-row"><span>ms / round</span><strong>${fmt(s.ms_a_round, 1)} ms</strong></div>`,
      })),
      { labelW: 195, rightW: 150, rowH: 27, width: 650, onSelect: openTarget }
    );

    /* Draw Quality Heatmap */
    const hmCols = ["gsm8k", "humaneval", "ifeval", "mmlu", "math500", "tools", "json", "vision", "long-context", "soak"];
    function hmCellStyle(pct) {
      if (pct >= 95) return "background:rgba(16,185,129,0.28);color:var(--c-pass)";
      if (pct >= 85) return "background:rgba(56,189,248,0.22);color:var(--c-m5)";
      if (pct >= 70) return "background:rgba(251,191,36,0.20);color:var(--c-spark)";
      return "background:rgba(244,63,94,0.20);color:var(--c-fail)";
    }

    function drawHeatmap() {
      const candidates = d.targets.filter((t) => {
        if (t.experimental) return false;
        const sc = t.suite_off || {};
        return hmCols.some((c) => sc[c]);
      });

      candidates.sort((a, b) => {
        const av = state.heatmapSort === "composite" ? (a.composite_quality ?? -1) : ((a.suite_off[state.heatmapSort] || {}).pct ?? -1);
        const bv = state.heatmapSort === "composite" ? (b.composite_quality ?? -1) : ((b.suite_off[state.heatmapSort] || {}).pct ?? -1);
        return bv - av;
      });

      const hmEl = document.getElementById("quality-heatmap");
      hmEl.innerHTML = `<table class="heatmap">
        <thead>
          <tr>
            <th style="text-align:left;padding-left:12px">Target</th>
            <th>HW</th>
            <th class="sortable ${state.heatmapSort === "composite" ? "sorted" : ""}" data-hm="composite" style="cursor:pointer">Avg %</th>
            ${hmCols.map((c) => `<th class="sortable ${state.heatmapSort === c ? "sorted" : ""}" data-hm="${c}" style="cursor:pointer">${c}</th>`).join("")}
          </tr>
        </thead>
        <tbody>
          ${candidates
            .map((t) => {
              const sc = t.suite_off || {};
              return `<tr>
                <td class="hm-model" data-go="${esc(t.target)}" title="${esc(t.model_name)}">${esc(t.target)}</td>
                <td><span class="hw-dot" style="display:inline-block;background:${C.hwColor(t.hw_key)}" title="${esc(t.hw_short)}"></span></td>
                <td>${t.composite_quality !== null ? `<span class="hm-cell" style="${hmCellStyle(t.composite_quality)}">${fmt(t.composite_quality, 1)}%</span>` : `<span class="delta-neu">-</span>`}</td>
                ${hmCols
                  .map((c) => {
                    const v = sc[c];
                    if (!v) return `<td class="delta-neu">-</td>`;
                    return `<td title="${esc(t.model_name)}: ${c} ${v.passed}/${v.cases} (${v.pct}%)"><span class="hm-cell" style="${hmCellStyle(v.pct)}">${v.passed}/${v.cases}</span></td>`;
                  })
                  .join("")}
              </tr>`;
            })
            .join("")}
        </tbody>
      </table>`;

      hmEl.querySelectorAll("[data-hm]").forEach((th) => {
        th.addEventListener("click", () => {
          state.heatmapSort = th.dataset.hm;
          drawHeatmap();
        });
      });
      hmEl.querySelectorAll("[data-go]").forEach((el) => {
        el.addEventListener("click", () => openTarget(el.dataset.go));
      });
    }

    document.getElementById("sc-preset").addEventListener("change", (e) => { state.scalePreset = e.target.value; drawScaling(); });
    document.getElementById("sc-metric").addEventListener("change", (e) => { state.scaleMetric = e.target.value; drawScaling(); });
    document.getElementById("sc-phase").addEventListener("change", (e) => { state.scalePhase = e.target.value; drawScaling(); });
    document.querySelectorAll("#pf-mode .seg-btn").forEach((btn) => {
      btn.addEventListener("click", () => {
        state.prefillMode = btn.dataset.m;
        document.querySelectorAll("#pf-mode .seg-btn").forEach((b) => b.classList.toggle("active", b === btn));
        drawPrefill();
      });
    });
    document.getElementById("pf-hw").addEventListener("change", (e) => { state.prefillHw = e.target.value; drawPrefill(); });

    drawScaling();
    drawPrefill();
    drawHeatmap();
  }

  /* VIEW 4: QUANTIZATION & VARIANT SHOWDOWNS */

  function renderQuant(app, groupId) {
    const d = state.data;
    if (groupId && !d.quant_groups.some((g) => g.id === groupId && (state.quantCat === "all" || g.category === state.quantCat))) {
      state.quantCat = "all";
    }
    const groups = d.quant_groups.filter((g) => state.quantCat === "all" || g.category === state.quantCat);

    app.innerHTML = `<div class="view-enter">
      <div class="section-head" style="margin-top:0">
        <div>
          <h2>Quantization, Drafting &amp; Hardware Showdowns</h2>
          <p>Controlled comparisons across precision formats (EXL3, FITQ 2.0, MLX 4/5/6/8-bit, NVFP4, MXFP8, FP8, QAT INT4, BF16), weight sizes, disk storage, speculative drafters, and hardware platforms.</p>
        </div>
        <div style="display:flex;gap:10px;flex-wrap:wrap;align-items:center">
          <div class="seg-group" id="q-cat">
            <button type="button" class="seg-btn ${state.quantCat === "all" ? "active" : ""}" data-cat="all">All (${d.quant_groups.length})</button>
            <button type="button" class="seg-btn ${state.quantCat === "quantization" ? "active" : ""}" data-cat="quantization">Quantization</button>
            <button type="button" class="seg-btn ${state.quantCat === "drafting" ? "active" : ""}" data-cat="drafting">Drafting</button>
            <button type="button" class="seg-btn ${state.quantCat === "hardware" ? "active" : ""}" data-cat="hardware">Cross-Hardware</button>
          </div>
          <select class="select" id="q-metric">
            <option value="c1_code" ${state.quantMetric === "c1_code" ? "selected" : ""}>1-Stream Speed (tok/s)</option>
            <option value="c1_avg" ${state.quantMetric === "c1_avg" ? "selected" : ""}>1-Stream Avg (tok/s)</option>
            <option value="peak_agg" ${state.quantMetric === "peak_agg" ? "selected" : ""}>Peak Aggregate (tok/s)</option>
            <option value="weight_gib" ${state.quantMetric === "weight_gib" ? "selected" : ""}>Weight Size (GiB)</option>
            <option value="disk_gib" ${state.quantMetric === "disk_gib" ? "selected" : ""}>Disk Storage (GiB)</option>
            <option value="composite" ${state.quantMetric === "composite" ? "selected" : ""}>Composite Quality (%)</option>
          </select>
        </div>
      </div>

      <div id="quant-cards"></div>
    </div>`;

    const host = document.getElementById("quant-cards");
    host.innerHTML = groups
      .map((g) => {
        const members = g.targets.map((id) => state.byId[id]).filter(Boolean);
        return `<section class="card ${groupId === g.id ? "card-targeted" : ""}" id="quant-group-${esc(g.id)}">
          <div class="card-header">
            <div>
              <div style="display:flex;align-items:center;gap:8px;margin-bottom:4px">
                <span class="pill pill-info">${esc(g.category)}</span>
                <span class="pill">${members.length} variants</span>
              </div>
              <h3 class="card-title">${esc(g.title)}</h3>
              <p class="card-sub">${esc(g.subtitle)}</p>
            </div>
            <div style="display:flex;gap:8px;flex-wrap:wrap">
              <button type="button" class="btn btn-sm copy-link-btn" data-copy-link="quant/${esc(g.id)}/">${LINK_SVG} Copy link</button>
              <button type="button" class="btn btn-sm" data-cmp-group="${esc(g.id)}">Open Top 4 in Comparator</button>
            </div>
          </div>
          <div class="chart-box" id="qb-${esc(g.id)}" style="margin-bottom:16px"></div>
          <div class="table-wrap">
            <table class="data-table">
              <thead>
                <tr>
                  <th>Target &amp; Format</th>
                  <th>Type</th>
                  <th class="num">Weights</th>
                  <th class="num">Disk</th>
                  <th>Hardware</th>
                  <th class="num">1s Code</th>
                  <th class="num">1s Prose</th>
                  <th class="num">Peak Agg</th>
                  <th class="num">Drafting</th>
                  <th class="num">GSM8K</th>
                  <th class="num">HumanEval</th>
                  <th class="num">IFEval</th>
                  <th class="num">MMLU</th>
                </tr>
              </thead>
              <tbody>
                ${members
                  .map((t) => {
                    const c1 = t.ruler && t.ruler.c1 ? t.ruler.c1 : {};
                    const sc = t.suite_off || {};
                    const cellSc = (k) => (sc[k] ? `${sc[k].passed}/${sc[k].cases}` : "-");
                    const isBase = t.target === g.baseline;
                    return `<tr class="row-clickable" data-go="${esc(t.target)}">
                      <td>
                        <div style="font-weight:600">${esc(t.model_name)} ${isBase ? `<span class="pill">baseline</span>` : ""}</div>
                        <div class="mono" style="font-size:11px;color:var(--ink-muted)">${esc(t.target)}</div>
                      </td>
                      <td>${wtBadge(t.weights)}</td>
                      <td class="num">${wtSizeCell(t.weights)}</td>
                      <td class="num">${diskSizeCell(t.weights)}</td>
                      <td>${hwBadge(t)}</td>
                      <td class="num">${c1.code ? fmt(c1.code, 1) : (t.speculative && t.speculative.drafted_tps ? `${fmt(t.speculative.drafted_tps, 1)} <span class="pill">spec</span>` : "-")}</td>
                      <td class="num">${c1.prose ? fmt(c1.prose, 1) : "-"}</td>
                      <td class="num">${t.ruler && t.ruler.peak_agg ? `${fmt(t.ruler.peak_agg, 1)} <span class="pill">c=${t.ruler.peak_c}</span>` : "-"}</td>
                      <td class="num">${t.rounds_c1 ? `${fmt(t.rounds_c1.tokens_a_round, 2)}/rnd` : (t.speculative && t.speculative.speedup ? `${fmt(t.speculative.speedup, 2)}x` : "-")}</td>
                      <td class="num">${cellSc("gsm8k")}</td>
                      <td class="num">${cellSc("humaneval")}</td>
                      <td class="num">${cellSc("ifeval")}</td>
                      <td class="num">${cellSc("mmlu")}</td>
                    </tr>`;
                  })
                  .join("")}
              </tbody>
            </table>
          </div>
        </section>`;
      })
      .join("");

    function getMetric(t) {
      if (state.quantMetric === "c1_code") {
        const sp = primarySpeed(t, "code");
        if (sp !== null && sp !== undefined) return sp;
        const hs = targetHeadlineSpeed(t);
        return hs && hs.unit === "tok/s" ? hs.value : null;
      }
      if (state.quantMetric === "c1_avg") {
        const sp = primarySpeed(t, "avg");
        if (sp !== null && sp !== undefined) return sp;
        const hs = targetHeadlineSpeed(t);
        return hs && hs.unit === "tok/s" ? hs.value : null;
      }
      if (state.quantMetric === "peak_agg") return peakAggSpeed(t, "max");
      if (state.quantMetric === "weight_gib") return t.weights && t.weights.weight_gib !== null && t.weights.weight_gib !== undefined ? Number(t.weights.weight_gib) : null;
      if (state.quantMetric === "disk_gib") return t.weights && t.weights.disk_gib !== null && t.weights.disk_gib !== undefined ? Number(t.weights.disk_gib) : null;
      return t.composite_quality;
    }

    groups.forEach((g) => {
      const members = g.targets.map((id) => state.byId[id]).filter(Boolean);
      const baseT = state.byId[g.baseline] || members[0];
      const baseV = baseT ? getMetric(baseT) : null;
      const isPct = state.quantMetric === "composite";
      const isGib = state.quantMetric === "weight_gib" || state.quantMetric === "disk_gib";

      const rows = members
        .map((t) => {
          const val = getMetric(t);
          if (val === null || val === undefined) return null;
          let deltaText = "";
          let deltaColor = "var(--ink-muted)";
          if (t.target === baseT.target) {
            deltaText = "baseline";
          } else if (baseV && baseV > 0) {
            if (isPct) {
              const diff = val - baseV;
              deltaText = `${diff >= 0 ? "+" : ""}${fmt(diff, 1)} pts`;
              deltaColor = diff >= 0 ? "var(--c-pass)" : "var(--c-fail)";
            } else if (isGib) {
              const pct = ((val - baseV) / baseV) * 100;
              deltaText = `${pct >= 0 ? "+" : ""}${fmt(pct, 0)}%`;
              deltaColor = pct <= 0 ? "var(--c-pass)" : "var(--c-warn)";
            } else {
              const mult = val / baseV;
              deltaText = `${fmt(mult, 2)}x`;
              deltaColor = mult >= 1 ? "var(--c-pass)" : "var(--c-fail)";
            }
          }
          const valText = isPct ? `${fmt(val, 1)}%` : isGib ? fmtGib(val) : `${fmt(val, 1)} tok/s`;
          return {
            target: t.target,
            label: t.target,
            value: val,
            valueText: valText,
            deltaText,
            deltaColor,
            hw_key: t.hw_key,
            tooltip: `<div class="tt-title">${esc(t.model_name)}</div>
                      ${t.weights && t.weights.type ? `<div class="tt-row"><span>Type</span><strong>${esc(t.weights.type)}</strong></div>` : ""}
                      ${t.weights && t.weights.weight_gib !== null && t.weights.weight_gib !== undefined ? `<div class="tt-row"><span>Weight Size</span><strong>${esc(fmtGib(t.weights.weight_gib))}</strong></div>` : ""}
                      ${t.weights && t.weights.disk_gib !== null && t.weights.disk_gib !== undefined ? `<div class="tt-row"><span>Disk Storage</span><strong>${esc(fmtGib(t.weights.disk_gib))}</strong></div>` : ""}
                      <div class="tt-row"><span>Hardware</span><strong>${esc(t.hw_short)}</strong></div>
                      <div class="tt-row"><span>Value</span><strong>${esc(valText)}</strong></div>
                      ${deltaText ? `<div class="tt-row"><span>vs baseline</span><strong>${esc(deltaText)}</strong></div>` : ""}`,
          };
        })
        .filter(Boolean)
        .sort((a, b) => (isGib ? a.value - b.value : b.value - a.value));

      C.horizontalBars(document.getElementById("qb-" + g.id), rows, {
        labelW: 225,
        rightW: 165,
        rowH: 30,
        width: 820,
        onSelect: openTarget,
      });
    });

    host.querySelectorAll("[data-go]").forEach((el) => el.addEventListener("click", () => openTarget(el.dataset.go)));
    host.querySelectorAll("[data-cmp-group]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const g = d.quant_groups.find((x) => x.id === btn.dataset.cmpGroup);
        if (!g) return;
        state.compareIds = g.targets.slice(0, 4);
        syncCompareUI();
        navigate("#/compare?t=" + encodeURIComponent(state.compareIds.join(",")));
      });
    });
    document.querySelectorAll("#q-cat .seg-btn").forEach((btn) => {
      btn.addEventListener("click", () => {
        state.quantCat = btn.dataset.cat;
        renderQuant(app);
      });
    });
    document.getElementById("q-metric").addEventListener("change", (e) => {
      state.quantMetric = e.target.value;
      renderQuant(app);
    });
    bindCopyButtons(app);
    if (groupId) scrollToEl(document.getElementById("quant-group-" + groupId));
  }

  /* VIEW 5: SPECIALIZED MODALITIES HUB (GPU DEMOS, 3D VOXELS, SPEECH, OCR, AGENTIC) */

  function renderModalities(app, sectionId) {
    const d = state.data;
    const demoCards = [];
    const gameCards = [];
    d.targets.forEach((t) => {
      getTargetGpuShaders(t).forEach((dm) => demoCards.push({ t, dm }));
      getTargetGames(t).forEach((dm) => gameCards.push({ t, dm }));
    });
    const demoTargets = d.targets.filter((t) => getTargetGpuShaders(t).length > 0);
    const gameTargets = d.targets.filter((t) => getTargetGames(t).length > 0);
    const voxelCards = [];
    d.targets.forEach((t) => {
      getTargetVoxels(t).forEach((vx) => voxelCards.push({ t, vx }));
    });
    const voxelTargets = d.targets.filter((t) => getTargetVoxels(t).length > 0);
    const videoTargets = d.targets
      .filter((t) => t.modality === "video" && t.videos)
      .sort((a, b) => ((a.videos && a.videos.base_s) || 9999) - ((b.videos && b.videos.base_s) || 9999));
    const totalVideoClips = videoTargets.reduce((s, t) => s + ((t.videos && t.videos.gallery_count) || 0), 0);
    const imageTargets = d.targets
      .filter((t) => t.modality === "image" && t.images)
      .sort((a, b) => {
        const ab = (a.images && a.images.benchmark_count) || 0;
        const bb = (b.images && b.images.benchmark_count) || 0;
        if (bb !== ab) return bb - ab;
        return ((a.images && (a.images.base_s || a.images.euler_50_s)) || 999) - ((b.images && (b.images.base_s || b.images.euler_50_s)) || 999);
      });
    const totalImageRefs = imageTargets.reduce((s, t) => s + ((t.images && t.images.gallery_count) || 0), 0);
    const speechTargets = d.targets.filter((t) => t.modality === "speech");
    const ocrTargets = d.targets
      .filter((t) => t.modality === "ocr")
      .sort((a, b) => ((b.ocr && b.ocr.decode_max) || 0) - ((a.ocr && a.ocr.decode_max) || 0));
    const agenticTargets = d.targets.filter((t) => t.agentic && t.agentic.length);

    const speechPlansOrder = [
      "speech",
      "speech-normalize",
      "speech-controls",
      "speech-concurrent",
      "speech-steer",
      "speech-laci",
      "speech-edit",
    ];
    const s5090 = state.byId["zonos3-mini-5090"];
    const sm5 = state.byId["zonos3-mini-m5"];

    const allDemoSpecs = Object.values(d.gpu_demo_scenes || {});
    const shaderScenesCount = allDemoSpecs.filter((s) => s && s.kind !== "game").length || 5;
    const voxelScenesCount = Object.keys(d.voxel_scenes || {}).length || 3;
    const showGamesTab = gameTargets.length > 0 || sectionId === "games";
    const normSection = sectionId === "images" ? "image" : (sectionId === "videos" ? "video" : sectionId);

    const tabs = [
      ...(videoTargets.length ? [{ id: "video", label: "Video Gen", count: totalVideoClips ? `${totalVideoClips} clips` : `${videoTargets.length} GPUs` }] : []),
      ...(imageTargets.length ? [{ id: "image", label: "Image Gen", count: totalImageRefs ? `${totalImageRefs} refs` : `${imageTargets.length} models` }] : []),
      ...(demoTargets.length ? [{ id: "demos", label: "GPU Shaders", count: `${shaderScenesCount} demos` }] : []),
      ...(showGamesTab ? [{ id: "games", label: "3D Games", count: gameTargets.length ? `${gameTargets.length} ${gameTargets.length === 1 ? "model" : "models"}` : "Torchlight" }] : []),
      ...(voxelTargets.length ? [{ id: "voxel", label: "3D Voxels", count: `${voxelScenesCount} scenes` }] : []),
      { id: "speech", label: "Speech & Audio", count: `${speechTargets.length} GPUs` },
      { id: "ocr", label: "Document OCR", count: `${ocrTargets.length} GPUs` },
      { id: "agentic", label: "Agentic Sessions", count: `${agenticTargets.reduce((s, t) => s + (t.agentic || []).length, 0)} runs` },
    ];
    const validIds = new Set(tabs.map((x) => x.id));
    let activeTab = normSection && validIds.has(normSection) ? normSection : (tabs[0] ? tabs[0].id : "speech");

    function renderActivePanel() {
      const panel = document.getElementById("mod-active-panel");
      if (!panel) return;

      if (activeTab === "video" && videoTargets.length) {
        const vBenchSpecs = Object.values(d.video_benchmarks || {}).sort((a, b) => (a.order || 99) - (b.order || 99));
        const fastestBase = Math.min(...videoTargets.map((t) => (t.videos && t.videos.base_s) || Infinity));
        const fastestDemo = Math.min(...videoTargets.map((t) => (t.videos && t.videos.demo_s) || Infinity));

        const chaptersHtml = vBenchSpecs
          .map((bp, idx) => {
            const entries = [];
            videoTargets.forEach((t) => {
              const items = collectVideoGalleryItems(t, t.videos);
              const match = items.find((it) => it.benchmark_id === bp.id && it.video_mp4);
              if (match) entries.push({ t, item: match });
            });
            if (!entries.length) return "";
            return `<div class="img-compare-chapter">
              <div class="img-compare-chapter-head">
                <div>
                  <div style="display:flex;align-items:center;gap:8px;flex-wrap:wrap;margin-bottom:4px">
                    <span class="pill ${bp.kind === "demo" ? "pill-draft" : "pill-info"}">#${idx + 1} &middot; ${esc(bp.category)}</span>
                    <span class="pill mono">${esc(bp.size)} &middot; ${bp.frames}f @ ${bp.fps}fps</span>
                    <span class="pill mono">seed ${esc(String(bp.seed))}</span>
                  </div>
                  <h4 style="margin:0;font-size:15px">${esc(bp.title)}</h4>
                  <p style="margin:4px 0 0;font-size:12.5px;color:var(--ink-muted)">${esc(bp.focus || "")}</p>
                </div>
                <button type="button" class="btn btn-subtle btn-xs" data-copy-raw="${esc(bp.prompt)}">Copy Prompt</button>
              </div>
              <div class="img-compare-prompt-box"><div><strong style="color:var(--ink)">Prompt:</strong> ${esc(bp.prompt)}</div></div>
              <div class="vid-gallery-grid">
                ${entries.map(({ t, item }) => renderVideoCaseTile(item, { targetBadge: `${t.hw_short || t.hardware}`, hidePrompt: true })).join("")}
              </div>
            </div>`;
          })
          .join("");

        panel.innerHTML = `<section class="kpi-grid">
            <div class="kpi-card">
              <span class="kpi-label">Verified Platforms</span>
              <span class="kpi-value">${videoTargets.length}</span>
              <span class="kpi-sub">Metal + CUDA sm_120 / sm_121</span>
            </div>
            <div class="kpi-card">
              <span class="kpi-label">Playable Clips</span>
              <span class="kpi-value" style="color:var(--c-m5)">${totalVideoClips}<span class="kpi-unit">MP4s</span></span>
              <span class="kpi-sub">synchronized 48 kHz stereo AAC</span>
            </div>
            <div class="kpi-card">
              <span class="kpi-label">Fastest 512x320 25f</span>
              <span class="kpi-value" style="color:var(--c-pass)">${Number.isFinite(fastestBase) ? fmt(fastestBase, 2) + `<span class="kpi-unit">s</span>` : "-"}</span>
              <span class="kpi-sub">official lossless BF16</span>
            </div>
            <div class="kpi-card">
              <span class="kpi-label">Fastest 768x512 49f</span>
              <span class="kpi-value" style="color:var(--c-draft)">${Number.isFinite(fastestDemo) ? fmt(fastestDemo, 2) + `<span class="kpi-unit">s</span>` : "-"}</span>
              <span class="kpi-sub">two-stage showcase demo</span>
            </div>
          </section>

          <section class="card">
            <div class="card-header">
              <div>
                <h3 class="card-title">Audio-Video Generation Cross-Hardware Summary</h3>
                <p class="card-sub">Official lossless BF16 LTX-2.5 served natively over <code>POST /v1/videos</code> across Metal and CUDA.</p>
              </div>
            </div>
            <div class="table-wrap">
              <table class="data-table">
                <thead>
                  <tr>
                    <th>Target</th>
                    <th>Hardware</th>
                    <th class="num">512x320 25f</th>
                    <th class="num">768x512 49f Demo</th>
                    <th class="num">Playable Clips</th>
                    <th class="num">Gates</th>
                    <th>Dossier</th>
                  </tr>
                </thead>
                <tbody>
                  ${videoTargets
                    .map((t) => {
                      const vd = t.videos || {};
                      return `<tr>
                        <td><strong>${esc(t.model_name)}</strong><div class="mono" style="font-size:11px;color:var(--ink-muted)">${esc(t.target)}</div></td>
                        <td><span class="hw-chip" style="border-color:${C.hwColor(t.hw_key)}"><span class="hw-dot" style="background:${C.hwColor(t.hw_key)}"></span>${esc(t.hw_short)}</span></td>
                        <td class="num mono" style="font-weight:700">${vd.base_s ? fmt(vd.base_s, 2) + " s" : "-"}</td>
                        <td class="num mono">${vd.demo_s ? fmt(vd.demo_s, 2) + " s" : "-"}</td>
                        <td class="num mono">${vd.gallery_count || 0}</td>
                        <td class="num"><span class="pill ${vd.ok ? "pill-pass" : "pill-fail"}">${vd.cases_passed}/${vd.cases_total}</span></td>
                        <td><a class="btn btn-xs" href="#/target/${encodeURIComponent(t.target)}">Open &rarr;</a></td>
                      </tr>`;
                    })
                    .join("")}
                </tbody>
              </table>
            </div>
          </section>

          ${chaptersHtml ? `<section class="card">
            <div class="card-header">
              <div>
                <h3 class="card-title">Side-by-Side Qualification &amp; Demo Videos</h3>
                <p class="card-sub">Identical prompts, resolutions, frame counts, and seeds played inline with synchronized 48 kHz stereo audio.</p>
              </div>
            </div>
            ${chaptersHtml}
          </section>` : ""}

          ${videoTargets.map((t) => renderVideoGalleryCard(t, `${t.model_name || t.target} (${t.hw_short || ""})`, { hideCompareBtn: true })).join("")}`;
        return;
      }

      if (activeTab === "image" && imageTargets.length) {
        const benchSpecs = Object.values(d.image_benchmarks || {}).sort((a, b) => (a.order || 99) - (b.order || 99));
        const fastest1024 = Math.min(
          ...imageTargets.map((t) => (t.images && (t.images.best_1024_s || t.images.base_s || t.images.euler_50_s)) || Infinity)
        );
        const editTargets = imageTargets.filter((t) => t.images && t.images.edit_supported);

        // Build side-by-side standardized benchmark prompt chapters across all image models
        const chaptersHtml = benchSpecs
          .map((bp, idx) => {
            const entries = [];
            imageTargets.forEach((t) => {
              const items = collectImageGalleryItems(t, t.images);
              const match = items.find((it) => it.benchmark_id === bp.id && it.image_png);
              if (match) entries.push({ t, item: match });
            });
            if (!entries.length) return "";
            const grpId = registerLightboxGroup(entries.map((e) => e.item));
            return `<div class="img-compare-chapter">
              <div class="img-compare-chapter-head">
                <div>
                  <div style="display:flex;align-items:center;gap:8px;flex-wrap:wrap;margin-bottom:4px">
                    <span class="pill pill-info">#${idx + 1} &middot; ${esc(bp.category)}</span>
                    <span class="pill mono">${esc(bp.size)}</span>
                    <span class="pill mono">seed ${esc(String(bp.seed))}</span>
                  </div>
                  <h4 style="margin:0;font-size:15px">${esc(bp.title)}</h4>
                  <p class="card-sub" style="margin-top:3px">${esc(bp.focus || "")}</p>
                </div>
                <span class="pill">${entries.length} ${entries.length === 1 ? "model" : "models"} rendered</span>
              </div>
              <div class="img-compare-prompt-box">
                <div><strong style="color:var(--ink)">Prompt:</strong> ${esc(bp.prompt)}</div>
                <button type="button" class="btn btn-subtle btn-xs" data-copy-raw="${esc(bp.prompt)}">Copy Prompt</button>
              </div>
              <div class="${entries.length >= 2 ? "img-gallery-grid-2" : "img-gallery-grid"}">
                ${entries
                  .map(({ t, item }, eIdx) => renderImageCaseTile(item, grpId, eIdx, {
                    showModelHeader: true,
                    hidePrompt: true,
                  }))
                  .join("")}
              </div>
            </div>`;
          })
          .filter(Boolean)
          .join("");

        // Native image-to-image edit showcase across targets that support POST /v1/images/edits
        const editShowcasesHtml = editTargets
          .map((t) => {
            const items = collectImageGalleryItems(t, t.images);
            const editItems = items.filter((it) => it.mode === "edit" && it.image_png);
            return editItems
              .map((ed) => {
                const srcItem = items.find((it) => it.key === ed.edit_of && it.image_png);
                if (!srcItem) return "";
                const pairGrp = registerLightboxGroup([srcItem, ed]);
                return `<div class="img-edit-showcase">
                  <div style="display:flex;justify-content:space-between;align-items:flex-start;gap:10px;flex-wrap:wrap">
                    <div>
                      <div style="display:flex;gap:6px;flex-wrap:wrap;margin-bottom:5px">
                        <span class="pill pill-draft">POST /v1/images/edits</span>
                        <span class="pill pill-info">${esc(t.model_name || t.target)}</span>
                        <span class="pill mono">${esc(ed.size || "1024x1024")} &middot; ${ed.steps || "?"} steps &middot; ${fmt(ed.s, 2)} s</span>
                      </div>
                      <h4 style="margin:0;font-size:14.5px">${esc(ed.label || ed.key)}</h4>
                    </div>
                    <a class="btn btn-subtle btn-xs" href="#/target/${encodeURIComponent(t.target)}">Open Dossier &rarr;</a>
                  </div>
                  <div class="img-compare-prompt-box" style="margin-top:10px;margin-bottom:0">
                    <div><strong style="color:var(--ink)">Edit Instruction:</strong> ${esc(ed.prompt || "")}</div>
                    <button type="button" class="btn btn-subtle btn-xs" data-copy-raw="${esc(ed.prompt || "")}">Copy Prompt</button>
                  </div>
                  <div class="img-edit-pair">
                    ${renderImageCaseTile(srcItem, pairGrp, 0, { badgeOverride: "BEFORE (Source Reference)", hidePrompt: true })}
                    <div class="img-edit-arrow" aria-hidden="true">&rarr;</div>
                    ${renderImageCaseTile(ed, pairGrp, 1, { badgeOverride: "AFTER (Edited Output)", hidePrompt: true })}
                  </div>
                </div>`;
              })
              .join("");
          })
          .filter(Boolean)
          .join("");

        panel.innerHTML = `<section class="card" id="mod-image">
          <div class="card-header">
            <div>
              <div style="display:flex;gap:8px;margin-bottom:6px;flex-wrap:wrap">
                <span class="pill pill-pass">Image Generation &amp; Editing</span>
                <span class="pill">${imageTargets.length} ${imageTargets.length === 1 ? "model" : "models"}</span>
                <span class="pill">${benchSpecs.length} default benchmark prompts</span>
                ${totalImageRefs ? `<span class="pill pill-info">${totalImageRefs} verified PNG references</span>` : ""}
              </div>
              <h3 class="card-title">Image Generation Benchmarks &amp; Default Reference Gallery</h3>
              <p class="card-sub">Every image target evaluated on identical 1024x1024 default benchmark prompts (photorealism, multi-line typography, night reflections, product macro, botanical illustration, and architecture), plus native image editing, sampler PSNR ablations, byte-exact determinism, and API refusal gates. Click any image to inspect full lossless 1:1 pixels.</p>
            </div>
            <button type="button" class="btn btn-sm copy-link-btn" data-copy-link="modalities/image/">${LINK_SVG} Copy link</button>
          </div>

          <div class="grid-4" style="margin-bottom:18px">
            <div class="kpi-card">
              <span class="kpi-label">Image Models</span>
              <span class="kpi-value" style="color:var(--c-m5)">${imageTargets.length}</span>
              <span class="kpi-sub">native TensorFold Metal 4</span>
            </div>
            <div class="kpi-card">
              <span class="kpi-label">Reference Gallery</span>
              <span class="kpi-value">${totalImageRefs}<span class="kpi-unit">PNGs</span></span>
              <span class="kpi-sub">${benchSpecs.length} standardized prompts + sweeps</span>
            </div>
            <div class="kpi-card">
              <span class="kpi-label">Fastest 1024x1024</span>
              <span class="kpi-value" style="color:var(--c-5090)">${Number.isFinite(fastest1024) ? fmt(fastest1024, 2) + `<span class="kpi-unit">s</span>` : "-"}</span>
              <span class="kpi-sub">warm single-image latency</span>
            </div>
            <div class="kpi-card">
              <span class="kpi-label">Native /v1/images/edits</span>
              <span class="kpi-value" style="color:var(--c-pass)">${editTargets.length}/${imageTargets.length}</span>
              <span class="kpi-sub">${editTargets.length ? editTargets.map((x) => x.model_name).join(", ") : "text-to-image only"}</span>
            </div>
          </div>

          <div class="table-wrap" style="margin-bottom:22px">
            <table class="data-table">
              <thead>
                <tr>
                  <th>Model &amp; Target</th>
                  <th>Hardware</th>
                  <th class="num">Default 1024px</th>
                  <th class="num">Fastest 1024px</th>
                  <th class="num">s / Step</th>
                  <th>Native Edits</th>
                  <th class="num">Ref Images</th>
                  <th>Gates</th>
                  <th class="num">Inspect</th>
                </tr>
              </thead>
              <tbody>
                ${imageTargets
                  .map((t) => {
                    const im = t.images || {};
                    const bS = im.base_s || im.euler_50_s;
                    const fS = im.best_1024_s || bS;
                    return `<tr class="row-clickable" data-go="${esc(t.target)}">
                      <td>
                        <div style="font-weight:700">${esc(t.model_name)}</div>
                        <div class="mono" style="font-size:11px;color:var(--ink-muted)">${esc(t.target)}</div>
                      </td>
                      <td>${hwBadge(t)}</td>
                      <td class="num">
                        <div style="font-weight:700;color:var(--c-m5)">${bS ? fmt(bS, 2) + " s" : "-"}</div>
                        <div class="mono" style="font-size:10.5px;color:var(--ink-muted)">${esc(im.base_label || "")}</div>
                      </td>
                      <td class="num" style="font-weight:600">${fS ? fmt(fS, 2) + " s" : "-"}</td>
                      <td class="num mono">${im.s_per_step ? fmt(im.s_per_step, 3) + " s" : "-"}</td>
                      <td>${im.edit_supported ? `<span class="pill pill-pass">YES (/v1/images/edits)</span>` : `<span class="pill">T2I only</span>`}</td>
                      <td class="num"><span class="pill pill-info">${im.gallery_count || 0} PNGs</span></td>
                      <td><span class="pill ${im.ok ? "pill-pass" : "pill-fail"}">${im.cases_passed}/${im.cases_total} PASS</span></td>
                      <td class="num" onclick="event.stopPropagation()">
                        <div style="display:inline-flex;gap:6px;align-items:center">
                          ${recipeBtn(t.recipe_url, t.recipe_repo, "Recipe")}
                          <a class="btn btn-sm" style="padding:3px 8px;font-size:11px" href="#/target/${encodeURIComponent(t.target)}">Dossier</a>
                        </div>
                      </td>
                    </tr>`;
                  })
                  .join("")}
              </tbody>
            </table>
          </div>

          ${chaptersHtml ? `
            <div style="margin-bottom:22px">
              <div class="card-header" style="padding:0;margin-bottom:14px;border:none">
                <div>
                  <h3 class="card-title">Side-by-Side Default Benchmark Prompts (${benchSpecs.length} Prompts)</h3>
                  <p class="card-sub">Identical prompts, seeds, and 1024x1024 output resolution rendered across every qualified image model. Click any image to compare full lossless pixels with keyboard arrows.</p>
                </div>
              </div>
              ${chaptersHtml}
            </div>
          ` : ""}

          ${editShowcasesHtml ? `
            <div style="margin-bottom:22px">
              <div class="card-header" style="padding:0;margin-bottom:12px;border:none">
                <div>
                  <h3 class="card-title">Image-to-Image Editing Showcase (POST /v1/images/edits)</h3>
                  <p class="card-sub">Reference image conditioning verified directly against the served editing endpoint.</p>
                </div>
              </div>
              ${editShowcasesHtml}
            </div>
          ` : ""}
        </section>

        ${imageTargets.map((t) => renderImageGalleryCard(t, t.model_name || t.target, { hideCompareBtn: true })).join("")}`;

        panel.querySelectorAll("[data-go]").forEach((el) => el.addEventListener("click", () => openTarget(el.dataset.go)));
        bindCopyButtons(panel);
        bindImageGallery(panel);
        return;
      }

      if (activeTab === "demos" && demoTargets.length) {
        panel.innerHTML = `<section class="card" id="mod-demos">
          <div class="card-header">
            <div>
              <div style="display:flex;gap:8px;margin-bottom:6px;flex-wrap:wrap">
                <span class="pill pill-pass">Real-Time GPU Shaders &amp; Graphics</span>
                <span class="pill">Zero-CDN WebGL2</span>
                <span class="pill">${shaderScenesCount} demos &middot; ${demoTargets.length} models</span>
              </div>
              <h3 class="card-title">Real-Time WebGL2 GPU Shaders &amp; Simulation Benchmarks</h3>
              <p class="card-sub">Five standalone single-file WebGL2 graphics demos (separate from the voxel and 3D game suites), ranked by first-shot pass rate and grouped cleanly by scene so you can compare every model side by side. Click any play button to run live in your browser.</p>
            </div>
            <div style="display:flex;gap:8px;flex-wrap:wrap;align-items:center">
              ${gameTargets.length ? `<a class="btn btn-subtle btn-sm" href="#/modalities/games">Torchlight Depths (${gameTargets.length}) &rarr;</a>` : ""}
              <button type="button" class="btn btn-sm copy-link-btn" data-copy-link="modalities/demos/">${LINK_SVG} Copy link</button>
            </div>
          </div>
          <div id="gpu-demo-explorer-root"></div>
        </section>`;
        mountDemoSuiteExplorer(document.getElementById("gpu-demo-explorer-root"), demoCards, { isGpuSuite: true, suiteKind: "demos" });
        bindCopyButtons(panel);
        return;
      }

      if (activeTab === "games") {
        const tlMeta = demoSceneMeta("torchlight-depths", "Torchlight Depths: Self-Playing 3D Isometric Dungeon Action Game", "3D Isometric Action Game (Three.js)");
        const tlCli = "python3 -m harness run <target> --plan torchlight-depths --no-restart";
        const tlCredit = parseCreditSource(tlMeta);
        panel.innerHTML = `<section class="card" id="mod-games">
          <div class="card-header">
            <div>
              <div style="display:flex;gap:8px;margin-bottom:6px;flex-wrap:wrap;align-items:center">
                <span class="pill pill-pass">Self-Playing 3D Action Game</span>
                <span class="pill">Three.js + Web Audio</span>
                ${renderPromptCreditPill(tlMeta)}
                <span class="pill">${gameTargets.length} ${gameTargets.length === 1 ? "model" : "models"}</span>
              </div>
              <h3 class="card-title">Torchlight Depths: Self-Playing 3D Isometric Dungeon Action Game</h3>
              <p class="card-sub">Optional single-file Three.js 3D game benchmark (original prompt created by ${tlCredit ? `<a href="${esc(tlCredit.url)}" target="_blank" rel="noopener"><strong>${esc(tlCredit.handle)}</strong> on X</a>` : "@loktar00"}), audited live in headless Chrome for real-time FPS, attract-mode hero exploration and combat, <code>window.__game</code> API, first-input player handover, and zero console errors. Whenever a model runs this suite, its playable build publishes automatically here and on its model page.</p>
            </div>
            <button type="button" class="btn btn-sm copy-link-btn" data-copy-link="modalities/games/">${LINK_SVG} Copy link</button>
          </div>
          ${renderPromptCreditBanner(tlMeta)}
          ${gameCards.length
            ? `<div id="game-demo-explorer-root"></div>`
            : `<div class="demo-matrix-card" style="margin-top:12px">
                <div class="demo-matrix-head">
                  <div>
                    <h4 class="demo-matrix-title">Opt-In Benchmark Ready</h4>
                    <p class="demo-matrix-sub">No model runs recorded yet. Run the optional Torchlight Depths plan against any configured target and push <code>stats/</code> to publish playable builds here and on that model's page automatically.</p>
                  </div>
                </div>
                <div class="demo-cli-strip">
                  <span class="demo-cli-label">Run &amp; publish</span>
                  <code class="demo-cli-code">${esc(tlCli)}</code>
                  <button type="button" class="btn btn-subtle btn-xs" data-copy-raw="${esc(tlCli)}">Copy CLI</button>
                </div>
                ${tlMeta.prompt ? `
                  <div style="padding:12px 18px 14px">
                    <details class="voxel-details voxel-prompt-details">
                      <summary>View Full Verbatim Torchlight Depths Prompt</summary>
                      <div class="voxel-prompt-body">
                        <div class="voxel-prompt-head">
                          <span class="mono" style="font-size:11.5px;color:var(--ink-muted)">torchlight-depths (kind=game, observe_s=14.0)</span>
                          <div style="display:flex;gap:6px;flex-wrap:wrap;align-items:center">
                            ${renderPromptCreditPill(tlMeta)}
                            <button type="button" class="btn btn-subtle btn-xs" data-copy-raw="${esc(tlMeta.prompt)}">Copy Prompt</button>
                          </div>
                        </div>
                        <pre class="voxel-prompt-pre">${esc(tlMeta.prompt)}</pre>
                      </div>
                    </details>
                  </div>
                ` : ""}
              </div>`}
        </section>`;
        if (gameCards.length) {
          mountDemoSuiteExplorer(document.getElementById("game-demo-explorer-root"), gameCards, { isGpuSuite: true, suiteKind: "games" });
        }
        bindCopyButtons(panel);
        return;
      }

      if (activeTab === "voxel" && voxelTargets.length) {
        panel.innerHTML = `<section class="card" id="mod-voxel">
          <div class="card-header">
            <div>
              <div style="display:flex;gap:8px;margin-bottom:6px;flex-wrap:wrap">
                <span class="pill pill-pass">3D Voxel Qualification</span>
                <span class="pill">Dioramas + 90s Demoscene</span>
                <span class="pill">${voxelScenesCount} scenes &middot; ${voxelTargets.length} models</span>
              </div>
              <h3 class="card-title">Creative 3D Voxel Dioramas &amp; 90s Voxel Demoscene Audit</h3>
              <p class="card-sub">Single-file Three.js 32x24x32 voxel dioramas audited in headless Chrome WebGL for procedural pixel-art textures, 0 duplicate voxels, 0 coplanar faces, and 0 px rotational z-fighting, plus the WebGL2 4-act 90s voxel demoscene (Second Voxelity '94).</p>
            </div>
            <button type="button" class="btn btn-sm copy-link-btn" data-copy-link="modalities/voxel/">${LINK_SVG} Copy link</button>
          </div>
          <div id="voxel-demo-explorer-root"></div>
        </section>`;
        mountDemoSuiteExplorer(document.getElementById("voxel-demo-explorer-root"), voxelCards.map(({ t, vx }) => ({ t, dm: vx })), { isGpuSuite: false });
        bindCopyButtons(panel);
        return;
      }

      if (activeTab === "speech") {
        panel.innerHTML = `<section class="card" id="mod-speech">
          <div class="card-header">
            <div>
              <div style="display:flex;gap:8px;margin-bottom:6px;flex-wrap:wrap">
                <span class="pill pill-draft">Speech TTS &amp; Audio Editing</span>
                <span class="pill">ZONOS3 Mini</span>
                <span class="pill">${speechTargets.reduce((s, t) => s + t.runs_count, 0)} runs</span>
              </div>
              <h3 class="card-title">ZONOS3 Mini: RTX 5090 (CUDA) vs Apple M5 Ultra (Metal)</h3>
              <p class="card-sub">Tests /v1/audio/speech and /v1/audio/edit across cloning, text normalization, speaker/decoder controls, 4-way concurrency determinism (18/18 equal to alone), steering, LACI durations, and region editing.</p>
            </div>
            <div style="display:flex;gap:8px;flex-wrap:wrap">
              <button type="button" class="btn btn-sm copy-link-btn" data-copy-link="modalities/speech/">${LINK_SVG} Copy link</button>
              ${s5090 ? `<button type="button" class="btn btn-sm" data-go="zonos3-mini-5090">5090 Dossier (${s5090.runs_count} runs)</button>` : ""}
              ${sm5 ? `<button type="button" class="btn btn-sm" data-go="zonos3-mini-m5">M5 Dossier (${sm5.runs_count} runs)</button>` : ""}
            </div>
          </div>

          <div class="grid-4" style="margin-bottom:18px">
            <div class="kpi-card">
              <span class="kpi-label">RTX 5090 Single / 4x Conc</span>
              <span class="kpi-value" style="color:var(--c-5090)">${s5090 && s5090.speech ? fmt(s5090.speech.peak_rt, 1) : "-"}x <span class="kpi-unit">/ ${s5090 && s5090.speech ? fmt(s5090.speech.peak_conc_rt, 1) : "-"}x RT</span></span>
              <span class="kpi-sub">First byte: ${s5090 && s5090.speech ? fmt(s5090.speech.best_ttfb, 2) : "-"} s &middot; cuBLAS decoder</span>
            </div>
            <div class="kpi-card">
              <span class="kpi-label">M5 Ultra Single / 4x Conc</span>
              <span class="kpi-value" style="color:var(--c-m5)">${sm5 && sm5.speech ? fmt(sm5.speech.peak_rt, 1) : "-"}x <span class="kpi-unit">/ ${sm5 && sm5.speech ? fmt(sm5.speech.peak_conc_rt, 1) : "-"}x RT</span></span>
              <span class="kpi-sub">First byte: ${sm5 && sm5.speech ? fmt(sm5.speech.best_ttfb, 2) : "-"} s &middot; TensorFold Metal</span>
            </div>
            <div class="kpi-card">
              <span class="kpi-label">Concurrency Determinism</span>
              <span class="kpi-value" style="color:var(--c-pass)">18 / 18</span>
              <span class="kpi-sub">4 requests at once byte-identical to alone (5 mixes)</span>
            </div>
            <div class="kpi-card">
              <span class="kpi-label">Speech Plan Coverage</span>
              <span class="kpi-value">${s5090 && s5090.speech ? s5090.speech.plans_passed : 0} / ${s5090 && s5090.speech ? s5090.speech.plans_total : 7}</span>
              <span class="kpi-sub">All 7 speech plans passing on both CUDA and Metal</span>
            </div>
          </div>

          <div class="table-wrap" style="margin-bottom:18px">
            <table class="data-table">
              <thead>
                <tr>
                  <th>Speech Plan</th>
                  <th>RTX 5090 (CUDA) Latest</th>
                  <th>Apple M5 Ultra (Metal) Latest</th>
                </tr>
              </thead>
              <tbody>
                ${speechPlansOrder
                  .map((pl) => {
                    const p5 = s5090 && s5090.speech ? s5090.speech.plans[pl] : null;
                    const pm = sm5 && sm5.speech ? sm5.speech.plans[pl] : null;
                    const renderCell = (p) => {
                      if (!p) return `<span class="delta-neu">-</span>`;
                      const badge = p.ok ? `<span class="pill pill-pass">PASS</span>` : `<span class="pill pill-fail">FAIL</span>`;
                      const stat = p.is_edit
                        ? `${p.passed}/${p.cases} edits (${fmt(p.edit_s_min, 2)}-${fmt(p.edit_s_max, 2)} s), aligned ${p.aligned_words || 0} words in ${fmt(p.align_s, 2)} s, refusals ${p.refusals || "-"}`
                        : `${p.passed}/${p.cases} spoken, ${fmt(p.rt_min, 1)}-${fmt(p.rt_max, 1)}x RT${p.conc_rt_max ? `, 4x conc ${fmt(p.conc_rt_max, 1)}x RT` : ""}, TTFB ${fmt(p.ttfb_min, 2)}-${fmt(p.ttfb_max, 2)} s${p.wer_max !== undefined ? `, WER ${p.wer_min.toFixed(3)}-${p.wer_max.toFixed(3)}` : ""}`;
                      return `<div style="display:flex;align-items:center;gap:8px;flex-wrap:wrap">${badge}<span class="mono" style="font-size:11.5px;color:var(--ink-2)">${esc(stat)}</span></div>`;
                    };
                    return `<tr>
                      <td class="mono" style="font-weight:600;white-space:nowrap">${esc(pl)}</td>
                      <td>${renderCell(p5)}</td>
                      <td>${renderCell(pm)}</td>
                    </tr>`;
                  })
                  .join("")}
              </tbody>
            </table>
          </div>

          <div class="grid-2">
            <div>
              <div class="kpi-label" style="margin-bottom:8px">RTX 5090 Peak Real-Time Factor Progression (${s5090 ? s5090.trend.length : 0} runs)</div>
              <div class="chart-box" id="speech-trend-5090"></div>
            </div>
            <div>
              <div class="kpi-label" style="margin-bottom:8px">Apple M5 Ultra Peak Real-Time Factor Progression (${sm5 ? sm5.trend.length : 0} runs)</div>
              <div class="chart-box" id="speech-trend-m5"></div>
            </div>
          </div>
        </section>`;
        if (s5090) C.targetTrend(document.getElementById("speech-trend-5090"), s5090.trend, { color: "var(--c-5090)" });
        if (sm5) C.targetTrend(document.getElementById("speech-trend-m5"), sm5.trend, { color: "var(--c-m5)" });
        panel.querySelectorAll("[data-go]").forEach((el) => el.addEventListener("click", () => openTarget(el.dataset.go)));
        bindCopyButtons(panel);
        return;
      }

      if (activeTab === "ocr") {
        panel.innerHTML = `<section class="card" id="mod-ocr">
          <div class="card-header">
            <div>
              <div style="display:flex;gap:8px;margin-bottom:6px;flex-wrap:wrap">
                <span class="pill pill-warn">Document OCR</span>
                <span class="pill">Unlimited-OCR-2 (bf16)</span>
                <span class="pill">${ocrTargets.reduce((s, t) => s + t.runs_count, 0)} runs across ${ocrTargets.length} platforms</span>
              </div>
              <h3 class="card-title">Unlimited-OCR-2 Cross-Hardware Benchmark</h3>
              <p class="card-sub">Full-page PNG document extraction measuring decode tok/s, 2-stream concurrency, reference similarity, boxless text exactness, and bounding-box coordinate drift.</p>
            </div>
            <button type="button" class="btn btn-sm copy-link-btn" data-copy-link="modalities/ocr/">${LINK_SVG} Copy link</button>
          </div>

          <div class="grid-2" style="margin-bottom:16px">
            <div>
              <div class="kpi-label" style="margin-bottom:8px">Single-Stream Peak OCR Decode (tok/s)</div>
              <div class="chart-box" id="ocr-hw-bars"></div>
            </div>
            <div>
              <div class="kpi-label" style="margin-bottom:8px">M5 Ultra Optimization Trend (225 to 309 tok/s across 16 runs)</div>
              <div class="chart-box" id="ocr-trend-m5"></div>
            </div>
          </div>

          <div class="table-wrap">
            <table class="data-table">
              <thead>
                <tr>
                  <th>Target</th>
                  <th>Hardware</th>
                  <th class="num">Decode (tok/s)</th>
                  <th class="num">2x Conc (tok/s)</th>
                  <th class="num">First Token</th>
                  <th class="num">Similarity</th>
                  <th class="num">Text Exact (no box)</th>
                  <th class="num">Box Drift</th>
                  <th class="num">Runs</th>
                </tr>
              </thead>
              <tbody>
                ${ocrTargets
                  .map((t) => {
                    const o = t.ocr || {};
                    return `<tr class="row-clickable" data-go="${esc(t.target)}">
                      <td class="mono" style="font-weight:600">${esc(t.target)}</td>
                      <td>${hwBadge(t)}</td>
                      <td class="num" style="font-weight:600">${o.decode_min ? `${fmt(o.decode_min, 0)}-${fmt(o.decode_max, 0)}` : "-"}</td>
                      <td class="num">${o.conc_min ? `${fmt(o.conc_min, 0)}-${fmt(o.conc_max, 0)}` : "-"}</td>
                      <td class="num">${o.ttft_min ? `${fmt(o.ttft_min, 2)}-${fmt(o.ttft_max, 2)} s` : "-"}</td>
                      <td class="num"><span class="pill pill-pass">${o.sim_min ? `${o.sim_min.toFixed(4)}-${o.sim_max.toFixed(4)}` : "-"}</span></td>
                      <td class="num">${o.text_exact !== undefined ? `${o.text_exact}/${o.text_cases}` : "-"}</td>
                      <td class="num">${o.box_moved !== undefined ? `${o.box_moved}/${o.box_total} (max ${o.box_max_drift})` : "-"}</td>
                      <td class="num">${t.runs_count}</td>
                    </tr>`;
                  })
                  .join("")}
              </tbody>
            </table>
          </div>
        </section>`;
        C.horizontalBars(
          document.getElementById("ocr-hw-bars"),
          ocrTargets.map((t) => ({
            target: t.target,
            label: t.hw_short,
            value: t.ocr ? t.ocr.decode_max : 0,
            valueText: t.ocr ? `${fmt(t.ocr.decode_max, 0)} tok/s` : "-",
            deltaText: t.ocr && t.ocr.conc_max ? `2x: ${fmt(t.ocr.conc_max, 0)}` : "",
            hw_key: t.hw_key,
            tooltip: `<div class="tt-title">${esc(t.target)} (${esc(t.hw_short)})</div>
                      <div class="tt-row"><span>Single-stream decode</span><strong>${t.ocr ? `${t.ocr.decode_min}-${t.ocr.decode_max} tok/s` : "-"}</strong></div>
                      <div class="tt-row"><span>Similarity</span><strong>${t.ocr && t.ocr.sim_min ? `${t.ocr.sim_min}-${t.ocr.sim_max}` : "-"}</strong></div>`,
          })),
          { labelW: 150, rightW: 155, rowH: 34, width: 640, onSelect: openTarget }
        );
        const ocrM5 = state.byId["unlimited-ocr-2-m5"];
        if (ocrM5) C.targetTrend(document.getElementById("ocr-trend-m5"), ocrM5.trend, { color: "var(--c-m5)" });
        panel.querySelectorAll("[data-go]").forEach((el) => el.addEventListener("click", () => openTarget(el.dataset.go)));
        bindCopyButtons(panel);
        return;
      }

      panel.innerHTML = `<section class="card" id="mod-agentic">
        <div class="card-header">
          <div>
            <div style="display:flex;gap:8px;margin-bottom:6px;flex-wrap:wrap">
              <span class="pill pill-info">Long-Context Agentic Tool Sessions</span>
              <span class="pill">Up to 207,045-token live prompts</span>
            </div>
            <h3 class="card-title">Multi-Turn Tool Trails &amp; Prompt Cache Scaling</h3>
            <p class="card-sub">Models follow a chain of repository modules via live tool calls to locate a buried configuration value across 128k to 262k context windows without looping or repeat reads.</p>
          </div>
          <button type="button" class="btn btn-sm copy-link-btn" data-copy-link="modalities/agentic/">${LINK_SVG} Copy link</button>
        </div>

        <div class="table-wrap">
          <table class="data-table">
            <thead>
              <tr>
                <th>Target</th>
                <th>Run &amp; Date</th>
                <th>Mode</th>
                <th>Result</th>
                <th class="num">Trail Modules</th>
                <th class="num">Replies</th>
                <th class="num">Repeat Reads</th>
                <th class="num">Peak Prompt</th>
                <th class="num">Wall Time</th>
              </tr>
            </thead>
            <tbody>
              ${agenticTargets
                .flatMap((t) =>
                  t.agentic.map((a) => `<tr class="row-clickable" data-go="${esc(t.target)}">
                    <td>
                      <div style="font-weight:600">${esc(t.model_name)}</div>
                      <div class="mono" style="font-size:11px;color:var(--ink-muted)">${esc(t.target)}</div>
                    </td>
                    <td class="mono" style="font-size:11.5px">${esc(a.date)}<br><span style="color:var(--ink-muted)">${esc(a.run)}</span></td>
                    <td><span class="pill">${esc(a.mode)}</span></td>
                    <td>${a.ok ? `<span class="pill pill-pass">PASS</span>` : `<span class="pill pill-fail">FAIL</span>`}</td>
                    <td class="num">${a.modules_read !== undefined ? `${a.modules_read}/${a.modules_total}` : "-"}</td>
                    <td class="num">${a.replies ?? "-"}</td>
                    <td class="num">${a.repeat_reads ?? "-"}</td>
                    <td class="num" style="font-weight:600">${a.peak_prompt ? a.peak_prompt.toLocaleString() + " tok" : "-"}</td>
                    <td class="num" style="font-weight:600">${a.seconds ? fmt(a.seconds, 1) + " s" : "-"}</td>
                  </tr>`)
                )
                .join("")}
            </tbody>
          </table>
        </div>
        <p class="card-sub" style="margin-top:14px">
          Note: On <code>qwen38-27b-m5</code> at 262k context with thinking on, expanding the Metal prompt cache from 8 GiB to 32 GiB eliminated 6 full-prompt recomputations and cut end-to-end wall time by <strong>5.2x</strong> (from 1,590.0 s down to 307.8 s, holding 27.4 GiB of states).
        </p>
      </section>`;
      panel.querySelectorAll("[data-go]").forEach((el) => el.addEventListener("click", () => openTarget(el.dataset.go)));
      bindCopyButtons(panel);
    }

    app.innerHTML = `<div class="view-enter">
      <section class="page-head">
        <div>
          <h1 class="page-title">Specialized Modalities &amp; Visual Demos</h1>
          <p class="page-sub">Interactive WebGL2 GPU shader benchmarks, self-playing 3D game benchmarks (Torchlight Depths), 3D voxel diorama and demoscene qualification, real-time speech synthesis, multi-GPU document OCR, and 262k-token agentic tool sessions.</p>
        </div>
      </section>

      <nav class="mod-tabs" id="mod-tabs" aria-label="Modality categories">
        ${tabs.map((tb) => `<button type="button" class="mod-tab-btn ${tb.id === activeTab ? "active" : ""}" data-mod-tab="${esc(tb.id)}">${esc(tb.label)} <span class="mod-tab-count">${esc(tb.count)}</span></button>`).join("")}
      </nav>

      <div id="mod-active-panel"></div>
    </div>`;

    app.querySelectorAll("#mod-tabs [data-mod-tab]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const next = btn.dataset.modTab;
        if (!next || next === activeTab) return;
        activeTab = next;
        app.querySelectorAll("#mod-tabs [data-mod-tab]").forEach((b) => b.classList.toggle("active", b === btn));
        syncHash("modalities/" + activeTab);
        updateActiveNav("modalities", activeTab);
        renderActivePanel();
      });
    });

    renderActivePanel();
  }

  /* VIEW 6: SIDE-BY-SIDE COMPARATOR */

  function renderCompare(app, params) {
    const d = state.data;
    if (params && params.get("t")) {
      const ids = params.get("t").split(",").map((s) => s.trim()).filter((id) => state.byId[id]).slice(0, 4);
      if (ids.length) {
        state.compareIds = ids;
        syncCompareUI();
      }
    }
    if (state.compareIds.length < 2) {
      state.compareIds = ["qwen38-27b-5090", "qwen38-27b-5090-mlx4", "cyber-frost-35b-nvfp4-5090"].filter((id) => state.byId[id]);
      syncCompareUI();
    }

    const presets = [
      { label: "RTX 5090 Quants (Qwen3.8-27B)", ids: ["qwen38-27b-5090", "qwen38-27b-5090-mlx4", "qwen38-27b-5090-mlx6", "qwen38-27b-5090-nvfp4"] },
      { label: "RTX 5090 Flagships", ids: ["cyber-frost-35b-nvfp4-5090", "qwen38-27b-5090", "nemotron-bolt-5090", "spark-x26-4b-5090"] },
      { label: "M5 Ultra Heavyweights", ids: ["ornith-15-122b-native-m5", "glm53-derisked-exl3-m5", "deepseek-v41-m5", "ripple-65b-nvfp4-dflash2-m5"] },
      { label: "Ripple-65B 2x2 Ablation", ids: ["ripple-65b-m5", "ripple-65b-dflash2-m5", "ripple-65b-nvfp4-m5", "ripple-65b-nvfp4-dflash2-m5"] },
      { label: "Unlimited-OCR-2 Across 4 GPUs", ids: ["unlimited-ocr-2-5090", "unlimited-ocr-2-m5", "unlimited-ocr-2-4080", "unlimited-ocr-2-gb10"] },
      { label: "ZONOS3 Speech: 5090 vs M5", ids: ["zonos3-mini-5090", "zonos3-mini-m5"] },
    ];

    const selected = state.compareIds.map((id) => state.byId[id]).filter(Boolean);
    const sortedTargets = [...d.targets].sort((a, b) => a.target.localeCompare(b.target));

    const slotSelectors = [0, 1, 2, 3]
      .map((slot) => {
        const cur = state.compareIds[slot] || "";
        return `<select class="select cmp-slot" data-slot="${slot}" aria-label="Target slot ${slot + 1}" style="flex:1 1 200px">
          <option value="">(Slot ${slot + 1}: None)</option>
          ${sortedTargets.map((t) => `<option value="${esc(t.target)}" ${cur === t.target ? "selected" : ""}>${esc(t.target)} (${esc(t.hw_short)})</option>`).join("")}
        </select>`;
      })
      .join("");

    // Collect union of all suite benchmarks & checks across selected targets
    const allBenches = d.meta.suite_order.filter((bk) => selected.some((t) => t.suite_off && t.suite_off[bk]));
    const allCheckKeys = Array.from(new Set(selected.flatMap((t) => Object.keys(t.latest_checks || {})))).sort();
    const prefillSeries = selected
      .map((t, idx) =>
        t.prefill_off && t.prefill_off.length
          ? { target: t.target, label: t.target, color: C.SERIES_PALETTE[idx % C.SERIES_PALETTE.length], points: t.prefill_off }
          : null
      )
      .filter(Boolean);

    app.innerHTML = `<div class="view-enter">
      <div class="section-head" style="margin-top:0">
        <div>
          <h2>Side-by-Side Target Comparator</h2>
          <p>Compare up to 4 targets across decode phases, prefill curves, speculative rounds, quality suites, and serving checks.</p>
        </div>
        <button type="button" class="btn btn-sm copy-link-btn" data-copy-link="#/compare?t=${encodeURIComponent(state.compareIds.join(","))}">${LINK_SVG} Copy comparison link</button>
      </div>

      <div class="card" style="padding:16px 18px">
        <div class="control-bar" style="margin-bottom:10px">${slotSelectors}</div>
        <div style="display:flex;flex-wrap:wrap;gap:6px;align-items:center">
          <span style="font-size:12px;color:var(--ink-muted);margin-right:4px">Presets:</span>
          ${presets.map((p, i) => `<button type="button" class="btn btn-sm cmp-preset" data-pi="${i}">${esc(p.label)}</button>`).join("")}
        </div>
      </div>

      ${selected.length >= 2 ? `
        <div class="grid-2">
          <div class="card">
            <div class="card-header">
              <div>
                <h3 class="card-title">Decode Throughput by Phase</h3>
                <p class="card-sub">Greedy 256-token ruler throughput across prose, code, structured, and list prompts.</p>
              </div>
              <div class="seg-group" id="cmp-phase-mode">
                <button type="button" class="seg-btn ${state.cmpPhaseMode === "c1" ? "active" : ""}" data-m="c1">1 Stream</button>
                <button type="button" class="seg-btn ${state.cmpPhaseMode === "peak" ? "active" : ""}" data-m="peak">Max Streams</button>
              </div>
            </div>
            <div class="chart-box" id="cmp-phase-chart"></div>
            <div class="chart-legend">
              ${selected.map((t, i) => `<span class="legend-item" data-go="${esc(t.target)}"><span class="legend-swatch" style="background:${C.SERIES_PALETTE[i % C.SERIES_PALETTE.length]}"></span>${esc(t.target)}</span>`).join("")}
            </div>
          </div>

          <div class="card">
            <div class="card-header">
              <div>
                <h3 class="card-title">Cold Prefill Overlay</h3>
                <p class="card-sub">Log-scale prompt ingestion throughput (thinking off) for selected targets with prefill telemetry.</p>
              </div>
            </div>
            <div class="chart-box" id="cmp-prefill-chart"></div>
          </div>
        </div>

        <div class="card">
          <div class="card-header">
            <div>
              <h3 class="card-title">Specs, Throughput &amp; Speculative Rounds</h3>
            </div>
          </div>
          <div class="table-wrap">
            <table class="data-table">
              <thead>
                <tr>
                  <th>Metric</th>
                  ${selected.map((t, i) => `<th><span class="hw-dot" style="display:inline-block;margin-right:6px;background:${C.SERIES_PALETTE[i % C.SERIES_PALETTE.length]}"></span><a href="#/target/${encodeURIComponent(t.target)}">${esc(t.target)}</a></th>`).join("")}
                </tr>
              </thead>
              <tbody>
                <tr><td>Model</td>${selected.map((t) => `<td style="font-weight:600">${esc(t.model_name)}</td>`).join("")}</tr>
                <tr><td>Weight Type</td>${selected.map((t) => `<td>${wtBadge(t.weights)}${t.weights && t.weights.type && t.weights.type !== t.weights.type_short ? ` <span class="mono" style="font-size:11px;color:var(--ink-muted)">${esc(t.weights.type)}</span>` : ""}</td>`).join("")}</tr>
                <tr><td>Weight Size (Loaded)</td>${selected.map((t) => `<td>${wtSizeCell(t.weights)}</td>`).join("")}</tr>
                <tr><td>Disk Storage Space</td>${selected.map((t) => `<td>${diskSizeCell(t.weights)}${t.weights && t.weights.note ? `<div class="mono" style="font-size:10.5px;color:var(--ink-muted)">${esc(t.weights.note)}</div>` : ""}</td>`).join("")}</tr>
                <tr><td>GitHub Recipe</td>${selected.map((t) => `<td>${t.recipe_url ? recipePill(t.recipe_url, t.recipe_repo, t.recipe_repo) : `<span class="delta-neu">-</span>`}</td>`).join("")}</tr>
                <tr><td>Hardware</td>${selected.map((t) => `<td>${hwBadge(t)}</td>`).join("")}</tr>
                <tr><td>Engine</td>${selected.map((t) => `<td class="mono" style="font-size:12px">${esc(t.engine_short)}</td>`).join("")}</tr>
                <tr><td>Context Window</td>${selected.map((t) => `<td class="mono">${t.served && t.served.context_length ? t.served.context_length.toLocaleString() : "-"}</td>`).join("")}</tr>
                <tr><td>1-Stream Code / Avg</td>${selected.map((t) => {
                  const c = primarySpeed(t, "code");
                  const a = primarySpeed(t, "avg");
                  return `<td class="mono" style="font-weight:600">${c ? `${fmt(c, 1)} / ${fmt(a, 1)} tok/s` : (t.speech ? `${fmt(t.speech.peak_rt, 1)}x RT` : "-")}</td>`;
                }).join("")}</tr>
                <tr><td>Peak Aggregate</td>${selected.map((t) => {
                  const p = peakAggSpeed(t, "max");
                  return `<td class="mono">${p ? `${fmt(p, 1)} tok/s (c=${t.ruler.peak_c})` : (t.speech && t.speech.peak_conc_rt ? `${fmt(t.speech.peak_conc_rt, 1)}x RT` : "-")}</td>`;
                }).join("")}</tr>
                <tr><td>Speculative Rounds (c=1)</td>${selected.map((t) => {
                  const r = t.rounds_c1;
                  return `<td class="mono">${r ? `${fmt(r.tokens_a_round, 2)} tok/rnd (${Math.round((r.accept_rate || 0) * 100)}% acc, ${fmt(r.ms_a_round, 1)} ms)` : "-"}</td>`;
                }).join("")}</tr>
                <tr><td>Composite Quality</td>${selected.map((t) => `<td class="mono" style="font-weight:600">${t.composite_quality !== null ? `${fmt(t.composite_quality, 1)}% (${t.composite_n} suites)` : "-"}</td>`).join("")}</tr>
                <tr><td>Runs / Last Measured</td>${selected.map((t) => `<td class="mono">${t.runs_count} &middot; ${esc(t.last_date)}</td>`).join("")}</tr>
              </tbody>
            </table>
          </div>
        </div>

        ${allBenches.length ? `
          <div class="card">
            <div class="card-header">
              <div>
                <h3 class="card-title">Quality Suite Breakdown (Thinking Off)</h3>
                <p class="card-sub">Highest score per row is highlighted in green.</p>
              </div>
            </div>
            <div class="table-wrap">
              <table class="data-table">
                <thead>
                  <tr>
                    <th>Benchmark</th>
                    ${selected.map((t) => `<th class="num">${esc(t.target)}</th>`).join("")}
                  </tr>
                </thead>
                <tbody>
                  ${allBenches
                    .map((bk) => {
                      const vals = selected.map((t) => (t.suite_off && t.suite_off[bk] ? t.suite_off[bk].pct : -1));
                      const best = Math.max(...vals);
                      return `<tr>
                        <td class="mono" style="font-weight:600">${esc(bk)}</td>
                        ${selected
                          .map((t) => {
                            const v = t.suite_off && t.suite_off[bk];
                            if (!v) return `<td class="num delta-neu">-</td>`;
                            const win = v.pct === best && vals.filter((x) => x >= 0).length > 1;
                            return `<td class="num" style="${win ? "color:var(--c-pass);font-weight:700" : ""}">${v.passed}/${v.cases} <span style="color:var(--ink-muted);font-size:11px">(${fmt(v.pct, 1)}%)</span></td>`;
                          })
                          .join("")}
                      </tr>`;
                    })
                    .join("")}
                </tbody>
              </table>
            </div>
          </div>
        ` : ""}

        ${allCheckKeys.length ? `
          <div class="card">
            <div class="card-header"><h3 class="card-title">Serving Verification Checks</h3></div>
            <div class="table-wrap">
              <table class="data-table">
                <thead>
                  <tr>
                    <th>Check</th>
                    ${selected.map((t) => `<th>${esc(t.target)}</th>`).join("")}
                  </tr>
                </thead>
                <tbody>
                  ${allCheckKeys
                    .map((ck) => `<tr>
                      <td class="mono" style="font-weight:600">${esc(ck)}</td>
                      ${selected
                        .map((t) => {
                          const v = (t.latest_checks || {})[ck];
                          if (!v) return `<td class="delta-neu">-</td>`;
                          const cls = v.ok === true ? "pill-pass" : v.ok === false ? "pill-fail" : "pill-info";
                          const lbl = v.ok === true ? "PASS" : v.ok === false ? "FAIL" : "MEASURED";
                          return `<td title="${esc(v.summary)}"><span class="pill ${cls}">${lbl}</span> <span class="mono" style="font-size:11px;color:var(--ink-muted)">${esc(v.summary.slice(0, 62))}${v.summary.length > 62 ? "..." : ""}</span></td>`;
                        })
                        .join("")}
                    </tr>`)
                    .join("")}
                </tbody>
              </table>
            </div>
          </div>
        ` : ""}
      ` : `<div class="card"><p class="card-sub">Select at least two targets above to compare.</p></div>`}
    </div>`;

    if (selected.length >= 2) {
      C.comparePhaseBars(document.getElementById("cmp-phase-chart"), selected, { mode: state.cmpPhaseMode });
      C.prefillCurves(document.getElementById("cmp-prefill-chart"), prefillSeries, { onSelect: openTarget });
    }

    app.querySelectorAll(".cmp-slot").forEach((sel) => {
      sel.addEventListener("change", () => {
        const next = [];
        app.querySelectorAll(".cmp-slot").forEach((s) => {
          if (s.value && !next.includes(s.value)) next.push(s.value);
        });
        state.compareIds = next;
        syncCompareUI();
        navigate("#/compare?t=" + encodeURIComponent(next.join(",")));
      });
    });

    app.querySelectorAll(".cmp-preset").forEach((btn) => {
      btn.addEventListener("click", () => {
        const p = presets[Number(btn.dataset.pi)];
        state.compareIds = p.ids.filter((id) => state.byId[id]);
        syncCompareUI();
        navigate("#/compare?t=" + encodeURIComponent(state.compareIds.join(",")));
      });
    });

    app.querySelectorAll("#cmp-phase-mode .seg-btn").forEach((btn) => {
      btn.addEventListener("click", () => {
        state.cmpPhaseMode = btn.dataset.m;
        renderCompare(app);
      });
    });
    app.querySelectorAll("[data-go]").forEach((el) => el.addEventListener("click", () => openTarget(el.dataset.go)));
    bindCopyButtons(app);
  }

  /* VIEW 7: TARGET DOSSIER */

  /* GPU DEMO & 3D VOXEL SHOWCASE ENGINE (RANKED, SCENE-FIRST, CLEAN COMPARISON) */

  const DEMO_SCENE_META = {
    "black-hole-lensing": {
      order: 1,
      short: "Event Horizon",
      summary: "Relativistic Kerr-like gravitational ray-bending, Doppler-beamed accretion disk, Einstein photon ring, and procedural starfield in WebGL2.",
    },
    "fractal-golden-cathedral": {
      order: 2,
      short: "Aurelia",
      summary: "Infinite 3D Mandelbox/KIFS signed-distance fractal cathedral with soft shadows, orbit-trap gold palettes, ambient occlusion, and volumetric light shafts.",
    },
    "gpu-curl-particles": {
      order: 3,
      short: "Aether Drift",
      summary: "100,000+ GPU ping-pong float-texture particles advected through 3D divergence-free curl noise with luminous trails and attractor choreography.",
    },
    "chrome-glass-kinetics": {
      order: 4,
      short: "Mercuria '94",
      summary: "90s demoscene mirror-chrome spheres, smooth-blended metaballs, and RGB Snell dispersion glass prism over a procedural horizon and studio HDRI.",
    },
    "navier-stokes-cymatics": {
      order: 5,
      short: "Chroma Fluid",
      summary: "Multi-pass WebGL2 2D Navier-Stokes fluid solver (advection, vorticity, Jacobi pressure projection) coupled with glowing Chladni cymatic nodal rings.",
    },
    "torchlight-depths": {
      order: 6,
      short: "Torchlight Depths",
      summary: "Self-playing 3D isometric dungeon action game in Three.js with dynamic torchlight shadows, half-res Bayer dither + tilt-shift post-process, AI combat/progression, Web Audio, and instant player handover.",
      credit: "https://x.com/loktar00/status/2135188103421657434",
      credit_label: "@loktar00",
    },
    "second-voxelity-94": {
      order: 1,
      short: "Second Voxelity '94",
      summary: "4-act 90s demoscene showcase rendered with a 3D DDA WebGL2 voxel raymarcher, starfield tunnel, voxel metaball crystal, and synthesized Web Audio.",
    },
    "terraced-aqueduct-glasshouse": {
      order: 2,
      short: "Terraced Aqueduct",
      summary: "32x24x32 Three.js voxel diorama featuring a stepped stone aqueduct and botanical glasshouse, audited across 8 angles for 0 px rotational z-fighting.",
    },
    "sunken-coral-metro": {
      order: 3,
      short: "Sunken Coral Metro",
      summary: "32x24x32 Three.js underwater metro station reclaimed by coral reefs, audited across 8 orbital angles for clean textures and zero coplanar overlap.",
    },
  };

  function getTargetVoxels(t) {
    if (!t) return [];
    if (Array.isArray(t.voxels) && t.voxels.length) {
      return t.voxels.filter((v) => v && v.scene_id);
    }
    return t.voxel && t.voxel.scene_id ? [t.voxel] : [];
  }

  function getTargetGpuDemos(t) {
    if (!t) return [];
    if (Array.isArray(t.gpu_demos) && t.gpu_demos.length) {
      return t.gpu_demos.filter((v) => v && v.scene_id);
    }
    return [];
  }

  function getTargetGpuShaders(t) {
    return getTargetGpuDemos(t).filter((dm) => !isGameEntry(dm));
  }

  function getTargetGames(t) {
    return getTargetGpuDemos(t).filter((dm) => isGameEntry(dm));
  }

  function getSceneSpec(sid) {
    const vScenes = (state.data && state.data.voxel_scenes) || {};
    const dScenes = (state.data && state.data.gpu_demo_scenes) || {};
    return (sid && (dScenes[sid] || vScenes[sid])) || null;
  }

  function getVoxelPrompt(vx) {
    if (!vx) return "";
    if (vx.prompt) return vx.prompt;
    const spec = getSceneSpec(vx.scene_id);
    return (spec && spec.prompt) || "";
  }

  function isGpuDemoEntry(vx) {
    if (!vx) return false;
    const dScenes = (state.data && state.data.gpu_demo_scenes) || {};
    return Boolean(vx.scene_id && dScenes[vx.scene_id]);
  }

  function isGameEntry(vx) {
    if (!vx) return false;
    if (vx.kind === "game" || vx.scene_id === "torchlight-depths") return true;
    const spec = getSceneSpec(vx.scene_id);
    return Boolean(spec && spec.kind === "game");
  }

  function isDemosceneEntry(vx) {
    if (!vx) return false;
    if (vx.kind === "demoscene" || vx.kind === "game") return true;
    const spec = getSceneSpec(vx.scene_id);
    return Boolean(spec && (spec.kind === "demoscene" || spec.kind === "game"));
  }

  function isReferenceTarget(t) {
    if (!t) return false;
    return t.hw_key === "cloud" || t.target === "gemini-4-neon";
  }

  function demoCliCommand(vx) {
    const sid = (vx && vx.scene_id) || "black-hole-lensing";
    if (isGameEntry(vx)) {
      return `python3 -m harness demo http://127.0.0.1:8888 --scene ${sid} --record --open`;
    }
    if (isGpuDemoEntry(vx)) {
      return `python3 -m harness demo http://127.0.0.1:8888 --scene ${sid} --open`;
    }
    return `python3 -m harness voxel http://127.0.0.1:8888 --scene ${sid} --open`;
  }

  function demoSceneMeta(sid, fallbackTitle, fallbackCat) {
    const meta = DEMO_SCENE_META[sid] || {};
    const spec = getSceneSpec(sid) || {};
    const title = spec.title || fallbackTitle || sid;
    return {
      id: sid,
      order: meta.order || 99,
      short: meta.short || title.split(":")[0],
      title,
      category: spec.category || fallbackCat || "",
      summary: meta.summary || "",
      prompt: spec.prompt || "",
      credit: spec.credit || meta.credit || "",
      credit_label: spec.credit_label || meta.credit_label || "",
    };
  }

  function evalDemoEntry(t, dm) {
    const isRef = isReferenceTarget(t);
    const modes = [];
    if (dm && dm.modes && typeof dm.modes === "object") {
      if (dm.modes.direct) modes.push({ key: "direct", label: dm.modes.direct.label || "Thinking Off", ...dm.modes.direct });
      if (dm.modes.thinking) modes.push({ key: "thinking", label: dm.modes.thinking.label || "Thinking On", ...dm.modes.thinking });
      for (const [k, v] of Object.entries(dm.modes)) {
        if (k !== "direct" && k !== "thinking" && v && typeof v === "object") {
          modes.push({ key: k, label: v.label || k, ...v });
        }
      }
    }
    if (!modes.length && dm) {
      modes.push({
        key: dm.mode || "single",
        label: isRef ? "Reference Implementation" : (dm.mode === "thinking" ? "Thinking On" : dm.mode === "direct" ? "Thinking Off" : "Result"),
        ok: Boolean(dm.ok),
        rendered: dm.rendered !== undefined && dm.rendered !== null ? Boolean(dm.rendered) : Boolean(dm.hero_png),
        repaired: Boolean(dm.repaired),
        attempts: dm.attempts || 1,
        hero_png: dm.hero_png,
        turntable_png: dm.turntable_png,
        heatmap_png: dm.heatmap_png,
        html_file: dm.html_file,
        badge_in_hero: dm.badge_in_hero,
        shader_errors: dm.shader_errors,
        game: dm.game,
        duplicate_voxels: dm.duplicate_voxels,
        coplanar_zfight_pairs: dm.coplanar_zfight_pairs,
        max_angle_zfight_px: dm.max_angle_zfight_px,
        theme_score: dm.theme_score,
        theme_total: dm.theme_total,
        min_orbit_delta: dm.min_orbit_delta,
        decode_tps: dm.avg_tps,
        avg_tps: dm.avg_tps,
        completion_tokens: dm.completion_tokens,
        finish: dm.finish,
        reasons: dm.reasons,
      });
    }

    const isDual = modes.length > 1;
    const isModeRendered = (m) => m.rendered === true || ((m.rendered === undefined || m.rendered === null) && Boolean(m.hero_png));
    const passModes = modes.filter((m) => m.ok === true);
    const renderedModes = modes.filter((m) => isModeRendered(m));
    const repairedCleanModes = modes.filter((m) => !m.ok && m.repaired && isModeRendered(m));
    const passCount = passModes.length;
    const modeCount = modes.length;
    const renderedCount = renderedModes.length;
    const repairedCleanCount = repairedCleanModes.length;

    const tpsList = modes.map((m) => Number(m.decode_tps ?? m.avg_tps ?? 0)).filter((v) => v > 0);
    const bestTps = tpsList.length ? Math.max(...tpsList) : 0;
    const avgTps = tpsList.length ? tpsList.reduce((a, b) => a + b, 0) / tpsList.length : 0;
    const motionList = modes.map((m) => Number(m.min_orbit_delta ?? 0)).filter((v) => v > 0);
    const bestMotion = motionList.length ? Math.max(...motionList) : 0;

    // Pick best runnable mode for 1-click Play buttons
    const withHtml = modes.filter((m) => m.html_file && (isRef || isModeRendered(m)));
    const playablePool = withHtml.length ? withHtml : modes.filter((m) => m.html_file);
    let bestMode = null;
    if (playablePool.length) {
      const sortedPlay = [...playablePool].sort((a, b) => {
        const ao = a.ok ? 2 : (isModeRendered(a) ? 1 : 0);
        const bo = b.ok ? 2 : (isModeRendered(b) ? 1 : 0);
        if (bo !== ao) return bo - ao;
        const am = Number(a.min_orbit_delta || 0);
        const bm = Number(b.min_orbit_delta || 0);
        if (bm !== am) return bm - am;
        return (b.key === "thinking" ? 1 : 0) - (a.key === "thinking" ? 1 : 0);
      });
      bestMode = sortedPlay[0];
    } else if (dm && dm.html_file) {
      bestMode = { html_file: dm.html_file, label: "Live Demo" };
    }

    let tier = 0;
    if (isRef) tier = 5;
    else if (passCount === modeCount && modeCount > 0) tier = 4;
    else if (passCount > 0) tier = 3;
    else if (repairedCleanCount > 0) tier = 2;
    else if (renderedCount > 0) tier = 1;

    let verdictLabel = "FAIL";
    let verdictClass = "pill-fail";
    let matrixLabel = "FAIL";
    let matrixClass = "st-fail";
    let dotColor = "var(--c-fail)";

    if (isRef) {
      verdictLabel = "Reference";
      verdictClass = "pill-ref";
      matrixLabel = "REF";
      matrixClass = "st-ref";
      dotColor = "#fbbf24";
    } else if (passCount === modeCount && modeCount > 0) {
      verdictLabel = isDual ? `${passCount}/${modeCount} First-Shot PASS` : "First-Shot PASS";
      verdictClass = "pill-pass";
      matrixLabel = isDual ? `${passCount}/${modeCount} PASS` : "PASS";
      matrixClass = "st-pass";
      dotColor = "var(--c-pass)";
    } else if (passCount > 0) {
      const who = passModes[0].label;
      verdictLabel = `${passCount}/${modeCount} PASS (${who})`;
      verdictClass = "pill-pass-soft";
      matrixLabel = `${passCount}/${modeCount} PASS`;
      matrixClass = "st-part";
      dotColor = "var(--accent)";
    } else if (repairedCleanCount > 0) {
      verdictLabel = "Repaired · Rendered";
      verdictClass = "pill-warn";
      matrixLabel = "Repaired";
      matrixClass = "st-warn";
      dotColor = "var(--c-warn)";
    } else if (renderedCount > 0) {
      verdictLabel = `Rendered (${renderedCount}/${modeCount})`;
      verdictClass = "pill-info";
      matrixLabel = "Rendered";
      matrixClass = "st-warn";
      dotColor = "var(--c-warn)";
    } else {
      verdictLabel = isDual ? `FAIL (0/${modeCount} rendered)` : "FAIL";
      verdictClass = "pill-fail";
      matrixLabel = "FAIL";
      matrixClass = "st-fail";
      dotColor = "var(--c-fail)";
    }

    return {
      isRef,
      isDual,
      modes,
      passCount,
      modeCount,
      renderedCount,
      repairedCleanCount,
      bestMode,
      bestTps,
      avgTps,
      bestMotion,
      tier,
      verdictLabel,
      verdictClass,
      matrixLabel,
      matrixClass,
      dotColor,
    };
  }

  function scoreTargetAcrossSuite(t, entries) {
    const isRef = isReferenceTarget(t);
    const byScene = new Map();
    let totalPassModes = 0;
    let totalModes = 0;
    let totalRenderedModes = 0;
    let scenesPassed = 0;
    let scenesRendered = 0;
    const tpsVals = [];

    (entries || []).forEach((dm) => {
      if (!dm || !dm.scene_id) return;
      const ev = evalDemoEntry(t, dm);
      byScene.set(dm.scene_id, { dm, ev });
      totalPassModes += ev.passCount;
      totalModes += ev.modeCount;
      totalRenderedModes += ev.renderedCount;
      if (ev.passCount > 0) scenesPassed += 1;
      if (ev.renderedCount > 0) scenesRendered += 1;
      if (ev.avgTps > 0) tpsVals.push(ev.avgTps);
    });

    const avgTps = tpsVals.length ? tpsVals.reduce((a, b) => a + b, 0) / tpsVals.length : 0;
    return {
      t,
      isRef,
      byScene,
      sceneCount: byScene.size,
      totalPassModes,
      totalModes,
      totalRenderedModes,
      scenesPassed,
      scenesRendered,
      avgTps,
    };
  }

  function sortScoredTargets(list, sortMode) {
    return [...list].sort((a, b) => {
      if (sortMode === "name") {
        return (a.t.model_name || a.t.target).localeCompare(b.t.model_name || b.t.target);
      }
      if (sortMode === "speed") {
        if (a.isRef !== b.isRef) return a.isRef ? 1 : -1;
        if (b.avgTps !== a.avgTps) return b.avgTps - a.avgTps;
        if (b.totalPassModes !== a.totalPassModes) return b.totalPassModes - a.totalPassModes;
        return (a.t.model_name || a.t.target).localeCompare(b.t.model_name || b.t.target);
      }
      // Default: "rank" - Reference pinned at top, then highest pass count, pass rate, scenes passed, rendered, speed
      if (a.isRef !== b.isRef) return a.isRef ? -1 : 1;
      if (b.totalPassModes !== a.totalPassModes) return b.totalPassModes - a.totalPassModes;
      const aRate = a.totalPassModes / Math.max(1, a.totalModes);
      const bRate = b.totalPassModes / Math.max(1, b.totalModes);
      if (bRate !== aRate) return bRate - aRate;
      if (b.scenesPassed !== a.scenesPassed) return b.scenesPassed - a.scenesPassed;
      if (b.totalRenderedModes !== a.totalRenderedModes) return b.totalRenderedModes - a.totalRenderedModes;
      if (b.avgTps !== a.avgTps) return b.avgTps - a.avgTps;
      return (a.t.model_name || a.t.target).localeCompare(b.t.model_name || b.t.target);
    });
  }

  function sortRowsForScene(rows, sortMode) {
    return [...rows].sort((a, b) => {
      if (sortMode === "name") {
        return (a.t.model_name || a.t.target).localeCompare(b.t.model_name || b.t.target);
      }
      if (sortMode === "speed") {
        if (a.ev.isRef !== b.ev.isRef) return a.ev.isRef ? 1 : -1;
        if (b.ev.bestTps !== a.ev.bestTps) return b.ev.bestTps - a.ev.bestTps;
        if (b.ev.tier !== a.ev.tier) return b.ev.tier - a.ev.tier;
        return (a.t.model_name || a.t.target).localeCompare(b.t.model_name || b.t.target);
      }
      if (a.ev.isRef !== b.ev.isRef) return a.ev.isRef ? -1 : 1;
      if (b.ev.tier !== a.ev.tier) return b.ev.tier - a.ev.tier;
      if (b.ev.passCount !== a.ev.passCount) return b.ev.passCount - a.ev.passCount;
      if (b.ev.renderedCount !== a.ev.renderedCount) return b.ev.renderedCount - a.ev.renderedCount;
      if (b.ev.bestTps !== a.ev.bestTps) return b.ev.bestTps - a.ev.bestTps;
      return (a.t.model_name || a.t.target).localeCompare(b.t.model_name || b.t.target);
    });
  }

  function fmtCompactTokens(n) {
    const v = Number(n || 0);
    if (!v) return "";
    if (v >= 10000) return `${(v / 1000).toFixed(1)}k tok`;
    return `${v.toLocaleString()} tok`;
  }

  function renderDemoTelemetryLine(m, isDemo, isGame = false) {
    const bits = [];
    const shErr = m.shader_errors;
    if (isGame) {
      const g = m.game || {};
      if (g.approx_fps) {
        bits.push(`<span class="t-ok">${fmt(g.approx_fps, 0)} fps</span>`);
      }
      if (g.hero_distance !== undefined && g.hero_distance !== null) {
        bits.push(`hero dist <span class="t-hi">${fmt(g.hero_distance, 1)}</span>`);
      }
      if (g.handover_ok === true) {
        bits.push(`<span class="t-ok">handover OK</span>`);
      } else if (g.initial_mode) {
        bits.push(`mode <span class="t-hi">${esc(g.initial_mode)}</span>`);
      }
    } else if (isDemo) {
      if (shErr !== null && shErr !== undefined) {
        bits.push(shErr === 0 ? `<span class="t-ok">0 shader err</span>` : `<span class="t-fail">${shErr} shader err</span>`);
      }
    } else {
      if (m.duplicate_voxels !== null && m.duplicate_voxels !== undefined) {
        bits.push(m.duplicate_voxels === 0 ? `<span class="t-ok">0 dup</span>` : `<span class="t-fail">${m.duplicate_voxels} dup</span>`);
      }
      if (m.coplanar_zfight_pairs !== null && m.coplanar_zfight_pairs !== undefined) {
        bits.push(m.coplanar_zfight_pairs === 0 ? `<span class="t-ok">0 coplanar</span>` : `<span class="t-fail">${m.coplanar_zfight_pairs} coplanar</span>`);
      }
      if (m.max_angle_zfight_px !== null && m.max_angle_zfight_px !== undefined) {
        bits.push(m.max_angle_zfight_px === 0 ? `<span class="t-ok">0 px z-fight</span>` : `<span class="t-warn">${m.max_angle_zfight_px} px z-fight</span>`);
      }
    }
    if (m.theme_total) {
      bits.push(`<span class="t-hi">${m.theme_score ?? 0}/${m.theme_total}</span> themes`);
    }
    if (m.min_orbit_delta !== null && m.min_orbit_delta !== undefined) {
      bits.push(`${isDemo ? "motion" : "orbit"} <span class="t-hi">${fmt(m.min_orbit_delta, 1)}</span>`);
    }
    const tokStr = fmtCompactTokens(m.completion_tokens);
    if (tokStr) bits.push(esc(tokStr));
    if (m.finish && m.finish !== "stop") {
      bits.push(`<span class="t-fail">finish=${esc(m.finish)}</span>`);
    }
    return bits.join(` <span style="opacity:0.4">&middot;</span> `);
  }

  function renderDemoHeroBox(t, title, m, opts = {}) {
    const modelLabel = t.model_name || t.served_model || t.target;
    const modeLabel = m.label || "";
    const heroUrl = m.hero_png ? assetUrl(m.hero_png) : "";
    const liveUrl = m.html_file ? assetUrl(m.html_file) : "";
    const isDemo = Boolean(opts.isDemo);
    const isGame = Boolean(opts.isGame);
    const launchText = isGame
      ? "Play Live Game"
      : (isDemo && opts.sceneId === "second-voxelity-94" ? "Run Live (Audio)" : "Launch Live Demo");
    const modeRendered = m.rendered === true || ((m.rendered === undefined || m.rendered === null) && Boolean(heroUrl));

    if (!heroUrl || !modeRendered) {
      const why = (m.reasons || []).slice(0, 2).join("; ") || (m.finish && m.finish !== "stop" ? `Stopped early (finish=${m.finish})` : "No rendered frame captured");
      return `<div class="voxel-hero-frame voxel-hero-empty">
        <strong>Not Rendered</strong>
        <span>${esc(why)}</span>
      </div>`;
    }

    return `<div class="voxel-hero-frame">
      ${m.badge_in_hero ? "" : `
        <div class="voxel-hero-badge" title="Generated by ${esc(modelLabel)}${modeLabel ? ` (${esc(modeLabel)})` : ""}">
          <span class="voxel-hero-badge-k">Generated by</span>
          <strong>${esc(modelLabel)}</strong>
          ${modeLabel ? `<span class="voxel-hero-badge-mode">${esc(modeLabel)}</span>` : ""}
        </div>`}
      <a class="voxel-hero-link" href="${esc(liveUrl || heroUrl)}" target="_blank" rel="noopener" title="Open live interactive WebGL demo by ${esc(modelLabel)}${modeLabel ? ` (${esc(modeLabel)})` : ""}">
        <img class="voxel-hero-img" src="${esc(heroUrl)}" alt="${esc(title)} rendered by ${esc(modelLabel)}" loading="lazy" />
        ${liveUrl ? `<span class="voxel-hero-play">&#9654; ${esc(launchText)}</span>` : ""}
      </a>
    </div>`;
  }

  function renderDemoModeTile(t, dm, m, opts = {}) {
    const isDemo = isDemosceneEntry(dm);
    const isGame = isGameEntry(dm);
    const title = dm.scene_title || dm.scene_id;
    const liveUrl = m.html_file ? assetUrl(m.html_file) : "";
    const absLiveUrl = m.html_file ? absAssetUrl(m.html_file) : "";
    const heroUrl = m.hero_png ? assetUrl(m.hero_png) : "";
    const turnUrl = m.turntable_png ? assetUrl(m.turntable_png) : "";
    const heatUrl = m.heatmap_png ? assetUrl(m.heatmap_png) : "";
    const tps = m.decode_tps ?? m.avg_tps;

    const modeRendered = m.rendered === true || ((m.rendered === undefined || m.rendered === null) && Boolean(heroUrl));
    let badgeHtml = `<span class="pill pill-fail">FAIL</span>`;
    if (m.ok) {
      badgeHtml = `<span class="pill pill-pass">PASS</span>`;
    } else if (m.repaired && modeRendered) {
      badgeHtml = `<span class="pill pill-warn">Repaired (${Number(m.attempts || 2)} tries)</span>`;
    } else if (modeRendered) {
      badgeHtml = `<span class="pill pill-info">Rendered</span>`;
    }

    const sheetLabel = isGame
      ? "8-Frame Live Gameplay Storyboard"
      : (isDemo ? "8-Frame Storyboard" : `8-Angle Turntable${heatUrl ? " + Heatmap" : ""}`);
    const dlName = (m.html_file || `${dm.scene_id}.scene.html`).split("/").pop();

    return `<div class="demo-mode-tile">
      <div class="demo-mode-head">
        <span class="demo-mode-title">
          <span>${esc(m.label)}</span>
          ${badgeHtml}
        </span>
        ${tps ? `<span class="demo-mode-speed">${fmt(tps, 1)} tok/s</span>` : ""}
      </div>
      ${renderDemoHeroBox(t, title, m, { isDemo, isGame, sceneId: dm.scene_id })}
      <div class="demo-telemetry-line">${renderDemoTelemetryLine(m, isDemo, isGame)}</div>
      <div class="demo-action-row">
        ${liveUrl ? `<a class="btn btn-primary btn-xs" href="${esc(liveUrl)}" target="_blank" rel="noopener">&#9654; Run Live</a>` : ""}
        ${liveUrl ? `<a class="btn btn-subtle btn-xs" href="${esc(liveUrl)}" download="${esc(dlName)}" title="Download standalone single-file HTML">HTML</a>` : ""}
        ${absLiveUrl ? `<button type="button" class="btn btn-subtle btn-xs" data-copy-raw="${esc(absLiveUrl)}" title="Copy direct link to run this demo">${LINK_SVG} Link</button>` : ""}
        ${heroUrl ? `<a class="btn btn-ghost btn-xs" href="${esc(heroUrl)}" target="_blank" rel="noopener">PNG</a>` : ""}
        ${turnUrl ? `<a class="btn btn-ghost btn-xs" href="${esc(turnUrl)}" target="_blank" rel="noopener">${isDemo ? "Storyboard" : "8-Angle"}</a>` : ""}
      </div>
      ${(turnUrl || heatUrl) ? `
        <details class="voxel-details">
          <summary>${esc(sheetLabel)}</summary>
          <div style="margin-top:10px;display:flex;flex-direction:column;gap:10px">
            ${turnUrl ? `<a href="${esc(turnUrl)}" target="_blank" rel="noopener"><img class="voxel-turntable-img" src="${esc(turnUrl)}" alt="${esc(sheetLabel)} (${esc(m.label)})" loading="lazy" /></a>` : ""}
            ${heatUrl ? `<a href="${esc(heatUrl)}" target="_blank" rel="noopener"><img class="voxel-turntable-img" src="${esc(heatUrl)}" alt="Z-fighting heatmap (${esc(m.label)})" loading="lazy" /></a>` : ""}
          </div>
        </details>
      ` : ""}
    </div>`;
  }

  function renderDemoComparisonRow(t, dm, opts = {}) {
    const ev = opts.ev || evalDemoEntry(t, dm);
    const isDemo = isDemosceneEntry(dm);
    const meta = demoSceneMeta(dm.scene_id, dm.scene_title, dm.category);
    const modelLabel = t.model_name || dm.model || t.served_model || t.target;
    const rankNum = opts.rankNum;
    const cardId = opts.cardId || "";
    const showSceneTitle = Boolean(opts.showSceneTitle);
    const showPromptDrawer = Boolean(opts.showPromptDrawer);
    const runHref = dm.run ? `#/target/${encodeURIComponent(t.target)}/${encodeURIComponent(dm.run)}` : `#/target/${encodeURIComponent(t.target)}`;

    let rankHtml = "";
    if (ev.isRef) {
      rankHtml = `<span class="rank-badge rank-ref" title="Reference implementation">REF</span>`;
    } else if (rankNum) {
      rankHtml = `<span class="rank-badge ${rankNum === 1 && ev.passCount > 0 ? "rank-top" : ""}">#${rankNum}</span>`;
    }

    const headLeft = showSceneTitle
      ? `<div class="demo-compare-identity">
          ${opts.sceneIndex ? `<span class="rank-badge">${String(opts.sceneIndex).padStart(2, "0")}</span>` : ""}
          <span class="demo-model-name">${esc(meta.title)}</span>
          ${meta.category ? `<span class="pill" style="font-size:10.5px">${esc(meta.category)}</span>` : ""}
        </div>`
      : `<div class="demo-compare-identity">
          ${rankHtml}
          <span class="demo-gen-tag">Generated by</span>
          <a class="demo-model-name" href="#/target/${encodeURIComponent(t.target)}">${esc(modelLabel)}</a>
          ${hwBadge(t)}
        </div>`;

    const headRight = `<div class="demo-compare-right">
      <span class="pill ${ev.verdictClass}">${esc(ev.verdictLabel)}</span>
      ${!opts.hideDossierLink ? `<a class="btn btn-ghost btn-xs" href="${esc(runHref)}">Dossier &rarr;</a>` : ""}
    </div>`;

    let bodyHtml = "";
    if (!ev.isRef && ev.renderedCount === 0) {
      // Compact honest failure row (no giant wasted empty frame boxes)
      const reasonBits = ev.modes.map((m) => {
        const why = (m.reasons || []).slice(0, 1).join("; ") || (m.finish && m.finish !== "stop" ? `finish=${m.finish}` : "did not render");
        const tps = m.decode_tps ?? m.avg_tps;
        return `<span><strong>${esc(m.label)}:</strong> ${esc(why)}${tps ? ` (${fmt(tps, 1)} tok/s)` : ""}</span>`;
      }).join("");
      const dlLinks = ev.modes
        .filter((m) => m.html_file)
        .map((m) => `<a class="btn btn-subtle btn-xs" href="${esc(assetUrl(m.html_file))}" download="${esc(m.html_file.split("/").pop())}">Download ${esc(m.label)} HTML</a>`)
        .join("");
      bodyHtml = `<div class="demo-fail-body">
        <div class="demo-fail-modes">${reasonBits}</div>
        ${dlLinks ? `<div class="demo-action-row">${dlLinks}</div>` : ""}
      </div>`;
    } else if (ev.isDual) {
      bodyHtml = `<div class="demo-dual-grid">
        ${ev.modes.map((m) => renderDemoModeTile(t, dm, m)).join("")}
      </div>`;
    } else {
      const m = ev.modes[0];
      const liveUrl = m.html_file ? assetUrl(m.html_file) : "";
      const absLiveUrl = m.html_file ? absAssetUrl(m.html_file) : "";
      const heroUrl = m.hero_png ? assetUrl(m.hero_png) : "";
      const turnUrl = m.turntable_png ? assetUrl(m.turntable_png) : "";
      const heatUrl = m.heatmap_png ? assetUrl(m.heatmap_png) : "";
      const dlName = (m.html_file || `${dm.scene_id}.scene.html`).split("/").pop();
      const isGame = isGameEntry(dm);
      const sheetLabel = isGame
        ? "8-Frame Live Gameplay Storyboard"
        : (isDemo
          ? (dm.scene_id === "second-voxelity-94" ? "4-Act Demoscene Storyboard (8 Frames)" : "8-Frame Timeline Storyboard")
          : `8-Angle 360-Degree Turntable${heatUrl ? " + Z-Fighting Heatmap" : ""}`);
      const gInfo = m.game || dm.game || {};
      const statBoxes = isGame
        ? [
            { k: "Live FPS", v: gInfo.approx_fps ? `${fmt(gInfo.approx_fps, 0)} fps` : "-", cls: gInfo.approx_fps >= 15 ? "color:var(--c-pass)" : "" },
            { k: "Themes Matched", v: m.theme_total ? `${m.theme_score ?? 0}/${m.theme_total}` : "-", cls: "" },
            { k: "Motion / Dist", v: gInfo.hero_distance !== undefined && gInfo.hero_distance !== null ? `${fmt(gInfo.hero_distance, 1)}u` : (m.min_orbit_delta !== null && m.min_orbit_delta !== undefined ? fmt(m.min_orbit_delta, 1) : "-"), cls: "" },
            { k: "Attribution", v: ev.isRef ? "Reference" : (m.decode_tps ? `${fmt(m.decode_tps, 1)} tok/s` : "Measured"), cls: "" },
          ]
        : (isDemo
          ? [
              { k: "Shader Errors", v: `${m.shader_errors ?? 0}`, cls: (m.shader_errors ?? 0) === 0 ? "color:var(--c-pass)" : "color:var(--c-fail)" },
              { k: "Themes Matched", v: m.theme_total ? `${m.theme_score ?? 0}/${m.theme_total}` : "-", cls: "" },
              { k: "Motion Delta", v: m.min_orbit_delta !== null && m.min_orbit_delta !== undefined ? fmt(m.min_orbit_delta, 1) : "-", cls: "" },
              { k: "Attribution", v: ev.isRef ? "Reference" : (m.decode_tps ? `${fmt(m.decode_tps, 1)} tok/s` : "Measured"), cls: "" },
            ]
          : [
              { k: "Duplicate Voxels", v: `${m.duplicate_voxels ?? 0}`, cls: (m.duplicate_voxels ?? 0) === 0 ? "color:var(--c-pass)" : "color:var(--c-fail)" },
              { k: "Coplanar Faces", v: `${m.coplanar_zfight_pairs ?? 0}`, cls: (m.coplanar_zfight_pairs ?? 0) === 0 ? "color:var(--c-pass)" : "color:var(--c-fail)" },
              { k: "Z-Fighting", v: `${m.max_angle_zfight_px ?? 0} px`, cls: (m.max_angle_zfight_px ?? 0) === 0 ? "color:var(--c-pass)" : "color:var(--c-warn)" },
              { k: "Orbit Delta", v: m.min_orbit_delta !== null && m.min_orbit_delta !== undefined ? fmt(m.min_orbit_delta, 1) : "-", cls: "" },
            ]);
      const creditInfo = parseCreditSource(meta);
      bodyHtml = `<div class="demo-single-layout">
        <div>${renderDemoHeroBox(t, meta.title, m, { isDemo, isGame, sceneId: dm.scene_id })}</div>
        <div class="demo-single-meta">
          <div style="font-size:13px;color:var(--ink-2);line-height:1.55">
            Generated by <strong>${esc(modelLabel)}</strong>${dm.date ? ` &middot; <span class="mono" style="color:var(--ink-muted)">${esc(dm.date)}</span>` : ""}
            ${creditInfo ? `<div class="prompt-credit-inline">${creditInfo.isX ? X_SVG : LINK_SVG}<span>Prompt created by <a href="${esc(creditInfo.profileUrl)}" target="_blank" rel="noopener">${esc(creditInfo.handle)}</a>${creditInfo.isX ? ` on X (<a href="${esc(creditInfo.url)}" target="_blank" rel="noopener">original post &#8599;</a>)` : ""}</span></div>` : ""}
          </div>
          <div class="demo-stat-grid">
            ${statBoxes.map((b) => `<div class="demo-stat-box"><div class="demo-stat-k">${esc(b.k)}</div><div class="demo-stat-v" ${b.cls ? `style="${b.cls}"` : ""}>${esc(b.v)}</div></div>`).join("")}
          </div>
          <div class="demo-action-row">
            ${liveUrl ? `<a class="btn btn-primary btn-sm" href="${esc(liveUrl)}" target="_blank" rel="noopener">&#9654; ${isGame ? "Play Live Game" : (isDemo && dm.scene_id === "second-voxelity-94" ? "Run Live Demo (Audio)" : "Run Live Demo")}</a>` : ""}
            ${liveUrl ? `<a class="btn btn-subtle btn-sm" href="${esc(liveUrl)}" download="${esc(dlName)}">Download HTML</a>` : ""}
            ${absLiveUrl ? `<button type="button" class="btn btn-subtle btn-sm" data-copy-raw="${esc(absLiveUrl)}">${LINK_SVG} Copy Link</button>` : ""}
            ${heroUrl ? `<a class="btn btn-ghost btn-sm" href="${esc(heroUrl)}" target="_blank" rel="noopener">Full PNG</a>` : ""}
          </div>
          ${(turnUrl || heatUrl) ? `
            <details class="voxel-details">
              <summary>${esc(sheetLabel)}</summary>
              <div style="margin-top:10px;display:flex;flex-direction:column;gap:10px">
                ${turnUrl ? `<a href="${esc(turnUrl)}" target="_blank" rel="noopener"><img class="voxel-turntable-img" src="${esc(turnUrl)}" alt="${esc(sheetLabel)}" loading="lazy" /></a>` : ""}
                ${heatUrl ? `<a href="${esc(heatUrl)}" target="_blank" rel="noopener"><img class="voxel-turntable-img" src="${esc(heatUrl)}" alt="Z-fighting heatmap" loading="lazy" /></a>` : ""}
              </div>
            </details>
          ` : ""}
        </div>
      </div>`;
    }

    const prompt = showPromptDrawer ? getVoxelPrompt(dm) : "";
    const creditHtml = renderPromptCreditPill(meta);
    const promptBlock = prompt
      ? `<div style="padding:0 18px 14px">
          <details class="voxel-details voxel-prompt-details">
            <summary>View Benchmark Prompt &amp; CLI Command</summary>
            <div class="voxel-prompt-body">
              <div class="voxel-prompt-head">
                <code class="demo-cli-code">${esc(demoCliCommand(dm))}</code>
                <div style="display:flex;gap:6px;flex-wrap:wrap;align-items:center">
                  ${creditHtml}
                  <button type="button" class="btn btn-subtle btn-xs" data-copy-raw="${esc(demoCliCommand(dm))}">Copy CLI</button>
                  <button type="button" class="btn btn-subtle btn-xs" data-copy-raw="${esc(prompt)}">Copy Prompt</button>
                </div>
              </div>
              <pre class="voxel-prompt-pre">${esc(prompt)}</pre>
            </div>
          </details>
        </div>`
      : "";

    return `<article class="demo-compare-card ${ev.isRef ? "is-ref" : ""}" ${cardId ? `id="${esc(cardId)}"` : ""}>
      <div class="demo-compare-head">${headLeft}${headRight}</div>
      ${bodyHtml}
      ${promptBlock}
    </article>`;
  }

  function renderDemoScoreboardMatrix(scoredTargets, scenes, opts = {}) {
    const isGames = opts.suiteKind === "games";
    const isGpu = Boolean(opts.isGpuSuite) && !isGames;
    const cliAll = isGames
      ? "python3 -m harness run <target> --plan torchlight-depths --no-restart"
      : (isGpu
        ? "python3 -m harness demo http://127.0.0.1:8888 --scene all --open"
        : "python3 -m harness voxel http://127.0.0.1:8888 --scene second-voxelity-94 --open");

    let localRank = 0;
    const rowsHtml = scoredTargets.map((row) => {
      if (!row.isRef) localRank += 1;
      const rankBadge = row.isRef
        ? `<span class="rank-badge rank-ref" title="Reference implementation">REF</span>`
        : `<span class="rank-badge ${localRank === 1 && row.totalPassModes > 0 ? "rank-top" : ""}">#${localRank}</span>`;
      const rowCls = row.isRef ? "demo-row-ref" : (localRank === 1 && row.totalPassModes > 0 ? "demo-row-leader" : "");
      const scoreMain = row.isRef
        ? `${row.sceneCount}/${row.sceneCount} Reference`
        : `${row.totalPassModes}/${row.totalModes} pass`;
      const scoreSub = row.isRef
        ? "Visual baseline"
        : `${row.totalRenderedModes}/${row.totalModes} rendered${row.avgTps > 0 ? ` · ${fmt(row.avgTps, 1)} tok/s` : ""}`;

      const cellsHtml = scenes.map((sc) => {
        const hit = row.byScene.get(sc.id);
        if (!hit) return `<td style="text-align:center"><span class="delta-neu">-</span></td>`;
        const { ev } = hit;
        const playUrl = (ev.isRef || ev.renderedCount > 0) && ev.bestMode && ev.bestMode.html_file ? assetUrl(ev.bestMode.html_file) : "";
        const tip = `${row.t.model_name}: ${ev.verdictLabel} on ${sc.short}. Click badge to inspect below.`;
        return `<td style="text-align:center">
          <div class="matrix-cell-wrap">
            <button type="button" class="matrix-status-btn ${ev.matrixClass}" data-jump-scene="${esc(sc.id)}" data-jump-target="${esc(row.t.target)}" title="${esc(tip)}">${esc(ev.matrixLabel)}</button>
            ${playUrl ? `<a class="matrix-play-link" href="${esc(playUrl)}" target="_blank" rel="noopener" title="Run ${esc(sc.short)} by ${esc(row.t.model_name)} live in a new tab">&#9654;</a>` : ""}
          </div>
        </td>`;
      }).join("");

      return `<tr class="${rowCls}">
        <td>${rankBadge}</td>
        <td>
          <div class="matrix-model-cell">
            <a class="matrix-model-link" href="#/target/${encodeURIComponent(row.t.target)}">${esc(row.t.model_name || row.t.target)}</a>
            <div>${hwBadge(row.t)}</div>
          </div>
        </td>
        <td class="matrix-score-cell">
          <div class="matrix-score-main">${esc(scoreMain)}</div>
          <div class="matrix-score-sub">${esc(scoreSub)}</div>
        </td>
        ${cellsHtml}
      </tr>`;
    }).join("");

    return `<div class="demo-matrix-card">
      <div class="demo-matrix-head">
        <div>
          <h4 class="demo-matrix-title">${isGames ? "Model x 3D Game Scoreboard" : (isGpu ? "Model x Demo Scoreboard" : "Model x Voxel Scene Scoreboard")}</h4>
          <p class="demo-matrix-sub">Ranked by first-shot passes, then rendered frames and decode speed. Click any status badge to jump directly to its side-by-side comparison, or click &#9654; to run live.</p>
        </div>
      </div>
      <div class="demo-matrix-scroll">
        <table class="demo-matrix-table">
          <thead>
            <tr>
              <th style="width:52px">Rank</th>
              <th>Model &amp; Hardware</th>
              <th>Overall</th>
              ${scenes.map((sc, i) => `<th class="col-scene" data-select-scene="${esc(sc.id)}" title="Filter to ${esc(sc.title)}">${String(i + 1).padStart(2, "0")}. ${esc(sc.short)}</th>`).join("")}
            </tr>
          </thead>
          <tbody>${rowsHtml}</tbody>
        </table>
      </div>
      <div class="demo-cli-strip">
        <span class="demo-cli-label">Run suite yourself</span>
        <code class="demo-cli-code">${esc(cliAll)}</code>
        <button type="button" class="btn btn-subtle btn-xs" data-copy-raw="${esc(cliAll)}">Copy CLI</button>
      </div>
    </div>`;
  }

  function mountDemoSuiteExplorer(root, items, opts = {}) {
    if (!root) return;
    const suiteKind = opts.suiteKind || (opts.isGpuSuite ? "demos" : "voxel");
    const isGames = suiteKind === "games";
    const isGpu = suiteKind === "demos";
    const prefix = isGames ? "game" : (isGpu ? "demo" : "voxel");
    const keyView = `${prefix}View`;
    const keyScene = `${prefix}Scene`;
    const keyFilter = `${prefix}Filter`;
    const keySort = `${prefix}Sort`;

    // Build canonical ordered scenes list from items
    const sceneMap = new Map();
    const byTarget = new Map();
    (items || []).forEach(({ t, dm }) => {
      if (!dm || !dm.scene_id) return;
      if (!sceneMap.has(dm.scene_id)) {
        sceneMap.set(dm.scene_id, demoSceneMeta(dm.scene_id, dm.scene_title, dm.category));
      }
      if (!byTarget.has(t.target)) {
        byTarget.set(t.target, { t, entries: [] });
      }
      byTarget.get(t.target).entries.push(dm);
    });

    const scenes = Array.from(sceneMap.values()).sort((a, b) => a.order - b.order || a.title.localeCompare(b.title));
    const scoredBase = Array.from(byTarget.values()).map(({ t, entries }) => scoreTargetAcrossSuite(t, entries));
    const rankedTargets = sortScoredTargets(scoredBase, "rank");

    if (state[keyScene] !== "all" && !sceneMap.has(state[keyScene])) {
      state[keyScene] = "all";
    }

    root.innerHTML = `
      ${renderDemoScoreboardMatrix(rankedTargets, scenes, { isGpuSuite: isGpu || isGames, suiteKind })}

      <div class="demo-toolbar">
        <div class="demo-toolbar-row">
          <div class="demo-scene-pills" id="${prefix}-scene-pills">
            <button type="button" class="demo-scene-pill ${state[keyScene] === "all" ? "active" : ""}" data-scene="all">All ${scenes.length} ${isGames ? (scenes.length === 1 ? "Game" : "Games") : (isGpu ? "Demos" : "Scenes")}</button>
            ${scenes.map((sc, i) => {
              const cnt = scoredBase.filter((r) => r.byScene.has(sc.id)).length;
              return `<button type="button" class="demo-scene-pill ${state[keyScene] === sc.id ? "active" : ""}" data-scene="${esc(sc.id)}"><span class="demo-scene-num">${String(i + 1).padStart(2, "0")}</span> ${esc(sc.short)} <span class="demo-scene-num">(${cnt})</span></button>`;
            }).join("")}
          </div>
          <div class="demo-controls-right">
            <div class="seg-group" id="${prefix}-view-group">
              <button type="button" class="seg-btn ${state[keyView] === "by-demo" ? "active" : ""}" data-dview="by-demo">By ${isGames ? "Game" : (isGpu ? "Demo" : "Scene")}</button>
              <button type="button" class="seg-btn ${state[keyView] === "by-model" ? "active" : ""}" data-dview="by-model">By Model</button>
            </div>
            <div class="seg-group" id="${prefix}-filter-group">
              <button type="button" class="seg-btn ${state[keyFilter] === "all" ? "active" : ""}" data-dfilter="all">All</button>
              <button type="button" class="seg-btn ${state[keyFilter] === "pass" ? "active" : ""}" data-dfilter="pass">Passing</button>
              <button type="button" class="seg-btn ${state[keyFilter] === "rendered" ? "active" : ""}" data-dfilter="rendered">Rendered</button>
            </div>
            <select class="select" id="${prefix}-sort-select" style="padding:6px 10px;font-size:12.5px">
              <option value="rank" ${state[keySort] === "rank" ? "selected" : ""}>Sort: Best Rank</option>
              <option value="speed" ${state[keySort] === "speed" ? "selected" : ""}>Sort: Fastest tok/s</option>
              <option value="name" ${state[keySort] === "name" ? "selected" : ""}>Sort: Model Name</option>
            </select>
          </div>
        </div>
      </div>

      <div class="demo-chapters-stack" id="${prefix}-explorer-body"></div>
    `;

    function matchesFilter(ev) {
      if (state[keyFilter] === "pass") return ev.isRef || ev.passCount > 0;
      if (state[keyFilter] === "rendered") return ev.isRef || ev.renderedCount > 0;
      return true;
    }

    function drawBody() {
      const body = document.getElementById(`${prefix}-explorer-body`);
      if (!body) return;
      const visibleScenes = state[keyScene] === "all" ? scenes : scenes.filter((s) => s.id === state[keyScene]);

      if (state[keyView] === "by-model") {
        const sortedModels = sortScoredTargets(scoredBase, state[keySort]);
        let rankCounter = 0;
        const sections = sortedModels.map((row) => {
          if (!row.isRef) rankCounter += 1;
          const modelScenes = visibleScenes
            .map((sc, idx) => {
              const hit = row.byScene.get(sc.id);
              if (!hit || !matchesFilter(hit.ev)) return null;
              return { sc, idx: sc.order || idx + 1, dm: hit.dm, ev: hit.ev };
            })
            .filter(Boolean);
          if (!modelScenes.length) return "";
          const badge = row.isRef
            ? `<span class="rank-badge rank-ref">REF</span>`
            : `<span class="rank-badge ${rankCounter === 1 && row.totalPassModes > 0 ? "rank-top" : ""}">#${rankCounter}</span>`;
          const tally = row.isRef
            ? `${row.sceneCount}/${row.sceneCount} Reference`
            : `${row.totalPassModes}/${row.totalModes} first-shot pass · ${row.totalRenderedModes}/${row.totalModes} rendered${row.avgTps > 0 ? ` · ${fmt(row.avgTps, 1)} tok/s avg` : ""}`;
          return `<section class="demo-chapter">
            <div class="demo-chapter-head">
              <div class="demo-chapter-left">
                ${badge}
                <div>
                  <div class="demo-chapter-title-row">
                    <h4 class="demo-chapter-title">${esc(row.t.model_name || row.t.target)}</h4>
                    ${hwBadge(row.t)}
                  </div>
                  <p class="demo-chapter-desc">${esc(tally)}</p>
                </div>
              </div>
              <div class="demo-chapter-actions">
                <a class="btn btn-subtle btn-sm" href="#/target/${encodeURIComponent(row.t.target)}">Target Dossier &rarr;</a>
              </div>
            </div>
            <div class="demo-compare-list">
              ${modelScenes.map(({ sc, idx, dm, ev }) => renderDemoComparisonRow(row.t, dm, {
                ev,
                sceneIndex: idx,
                showSceneTitle: true,
                hideDossierLink: true,
                cardId: `demo-card-${prefix}-${sc.id}-${row.t.target}`,
              })).join("")}
            </div>
          </section>`;
        }).filter(Boolean);

        body.innerHTML = sections.length
          ? sections.join("")
          : `<div class="card" style="text-align:center;color:var(--ink-muted)">No demos match the active filter.</div>`;
        bindCopyButtons(body);
        return;
      }

      // Default: "by-demo" (Scene-first comparison chapters!)
      const chapters = visibleScenes.map((sc) => {
        const sceneIdx = scenes.findIndex((s) => s.id === sc.id) + 1;
        const rawRows = [];
        scoredBase.forEach((mRow) => {
          const hit = mRow.byScene.get(sc.id);
          if (hit) rawRows.push({ t: mRow.t, dm: hit.dm, ev: hit.ev });
        });
        const sortedAll = sortRowsForScene(rawRows, state[keySort]);
        const localTotal = rawRows.filter((r) => !r.ev.isRef).length;
        const localPass = rawRows.filter((r) => !r.ev.isRef && r.ev.passCount > 0).length;
        const localRendered = rawRows.filter((r) => !r.ev.isRef && r.ev.renderedCount > 0).length;
        const filteredRows = sortedAll.filter((r) => matchesFilter(r.ev));
        if (!filteredRows.length) return "";

        const cliCmd = demoCliCommand({ scene_id: sc.id });
        const promptDrawerId = `prompt-drawer-${prefix}-${sc.id}`;
        let localRankNum = 0;

        return `<section class="demo-chapter" id="demo-chapter-${esc(prefix)}-${esc(sc.id)}">
          <div class="demo-chapter-head">
            <div class="demo-chapter-left">
              <span class="demo-chapter-num">${String(sceneIdx).padStart(2, "0")}</span>
              <div>
                <div class="demo-chapter-title-row">
                  <h4 class="demo-chapter-title">${esc(sc.title)}</h4>
                  ${sc.category ? `<span class="pill pill-info">${esc(sc.category)}</span>` : ""}
                  ${renderPromptCreditPill(sc)}
                  ${localTotal > 0 ? `<span class="pill ${localPass > 0 ? "pill-pass" : "pill-warn"}">${localPass}/${localTotal} local passed &middot; ${localRendered}/${localTotal} rendered</span>` : ""}
                </div>
                ${sc.summary ? `<p class="demo-chapter-desc">${esc(sc.summary)}</p>` : ""}
              </div>
            </div>
            <div class="demo-chapter-actions">
              ${sc.prompt ? `<button type="button" class="btn btn-subtle btn-sm" data-toggle-prompt="${esc(promptDrawerId)}">View Prompt</button>` : ""}
              <button type="button" class="btn btn-subtle btn-sm" data-copy-raw="${esc(cliCmd)}" title="${esc(cliCmd)}">Copy CLI</button>
            </div>
          </div>
          ${sc.prompt ? `
            <div class="voxel-details voxel-prompt-details" id="${esc(promptDrawerId)}" hidden>
              <div class="voxel-prompt-head">
                <span class="mono" style="font-size:11.5px;color:var(--ink-muted)">Prompt used for "${esc(sc.title)}" (${esc(sc.id)})</span>
                <div style="display:flex;gap:6px;flex-wrap:wrap;align-items:center">
                  ${renderPromptCreditPill(sc)}
                  <button type="button" class="btn btn-subtle btn-xs" data-copy-raw="${esc(sc.prompt)}">Copy Prompt</button>
                </div>
              </div>
              <pre class="voxel-prompt-pre" style="margin-top:8px">${esc(sc.prompt)}</pre>
            </div>
          ` : ""}
          <div class="demo-compare-list">
            ${filteredRows.map(({ t, dm, ev }) => {
              if (!ev.isRef) localRankNum += 1;
              return renderDemoComparisonRow(t, dm, {
                ev,
                rankNum: ev.isRef ? 0 : localRankNum,
                cardId: `demo-card-${prefix}-${sc.id}-${t.target}`,
              });
            }).join("")}
          </div>
        </section>`;
      }).filter(Boolean);

      body.innerHTML = chapters.length
        ? chapters.join("")
        : `<div class="card" style="text-align:center;color:var(--ink-muted)">No demos match the active filter. Try switching filter to "All".</div>`;

      body.querySelectorAll("[data-toggle-prompt]").forEach((btn) => {
        btn.addEventListener("click", () => {
          const el = document.getElementById(btn.dataset.togglePrompt);
          if (!el) return;
          const nowHidden = !el.hidden;
          el.hidden = nowHidden;
          btn.textContent = nowHidden ? "View Prompt" : "Hide Prompt";
        });
      });
      bindCopyButtons(body);
    }

    function syncScenePills() {
      root.querySelectorAll(`#${prefix}-scene-pills [data-scene]`).forEach((b) => {
        b.classList.toggle("active", b.dataset.scene === state[keyScene]);
      });
    }

    // Wire toolbar controls
    root.querySelectorAll(`#${prefix}-scene-pills [data-scene]`).forEach((btn) => {
      btn.addEventListener("click", () => {
        state[keyScene] = btn.dataset.scene;
        syncScenePills();
        drawBody();
      });
    });

    root.querySelectorAll(`#${prefix}-view-group [data-dview]`).forEach((btn) => {
      btn.addEventListener("click", () => {
        state[keyView] = btn.dataset.dview;
        root.querySelectorAll(`#${prefix}-view-group [data-dview]`).forEach((b) => b.classList.toggle("active", b === btn));
        drawBody();
      });
    });

    root.querySelectorAll(`#${prefix}-filter-group [data-dfilter]`).forEach((btn) => {
      btn.addEventListener("click", () => {
        state[keyFilter] = btn.dataset.dfilter;
        root.querySelectorAll(`#${prefix}-filter-group [data-dfilter]`).forEach((b) => b.classList.toggle("active", b === btn));
        drawBody();
      });
    });

    const sortEl = document.getElementById(`${prefix}-sort-select`);
    if (sortEl) {
      sortEl.addEventListener("change", () => {
        state[keySort] = sortEl.value;
        drawBody();
      });
    }

    // Wire Scoreboard Matrix column headers (click to filter to scene) & status badges (click to jump)
    root.querySelectorAll("[data-select-scene]").forEach((th) => {
      th.addEventListener("click", () => {
        const sid = th.dataset.selectScene;
        state[keyScene] = state[keyScene] === sid ? "all" : sid;
        syncScenePills();
        drawBody();
        const ch = document.getElementById(`demo-chapter-${prefix}-${sid}`);
        if (ch) scrollToEl(ch);
      });
    });

    root.querySelectorAll("[data-jump-scene]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const sid = btn.dataset.jumpScene;
        const tid = btn.dataset.jumpTarget;
        if (state[keyScene] !== "all" && state[keyScene] !== sid) {
          state[keyScene] = sid;
          syncScenePills();
        }
        if (state[keyFilter] !== "all") {
          state[keyFilter] = "all";
          root.querySelectorAll(`#${prefix}-filter-group [data-dfilter]`).forEach((b) => b.classList.toggle("active", b.dataset.dfilter === "all"));
        }
        drawBody();
        const targetCard = document.getElementById(`demo-card-${prefix}-${sid}-${tid}`);
        if (targetCard) {
          root.querySelectorAll(".demo-compare-card.is-targeted").forEach((c) => c.classList.remove("is-targeted"));
          targetCard.classList.add("is-targeted");
          scrollToEl(targetCard);
        }
      });
    });

    bindCopyButtons(root);
    drawBody();
  }

  function renderDossierDemoStrip(t, entries) {
    const chips = (entries || []).map((dm, idx) => {
      const ev = evalDemoEntry(t, dm);
      const meta = demoSceneMeta(dm.scene_id, dm.scene_title, dm.category);
      const playUrl = ev.bestMode && ev.bestMode.html_file ? assetUrl(ev.bestMode.html_file) : "";
      if (playUrl) {
        return `<a class="dossier-demo-chip" href="${esc(playUrl)}" target="_blank" rel="noopener" title="Run ${esc(meta.title)} live (${esc(ev.verdictLabel)})">
          <span class="dossier-demo-dot" style="background:${ev.dotColor}"></span>
          <span>${String(idx + 1).padStart(2, "0")}. ${esc(meta.short)}</span>
          <span style="color:var(--accent);font-size:11px">&#9654;</span>
        </a>`;
      }
      return `<span class="dossier-demo-chip" style="opacity:0.75">
        <span class="dossier-demo-dot" style="background:${ev.dotColor}"></span>
        <span>${String(idx + 1).padStart(2, "0")}. ${esc(meta.short)}</span>
      </span>`;
    }).join("");
    return `<div class="dossier-demo-strip">
      <span class="demo-cli-label" style="margin-right:4px">Quick launch</span>
      ${chips}
    </div>`;
  }

  function renderGameDemoCard(t, headingPrefix = "") {
    const raw = getTargetGames(t);
    if (!raw.length) return "";
    const gms = [...raw].sort((a, b) => demoSceneMeta(a.scene_id).order - demoSceneMeta(b.scene_id).order);
    const sc = scoreTargetAcrossSuite(t, gms);
    const tally = sc.isRef
      ? `${gms.length}/${gms.length} Reference`
      : `${sc.totalPassModes}/${sc.totalModes} first-shot pass · ${sc.totalRenderedModes}/${sc.totalModes} rendered`;
    const firstMeta = demoSceneMeta(gms[0].scene_id, gms[0].scene_title, gms[0].category);
    const firstCredit = parseCreditSource(firstMeta);
    return `<section class="card">
      <div class="card-header">
        <div>
          <div style="display:flex;gap:8px;margin-bottom:6px;flex-wrap:wrap;align-items:center">
            <span class="pill pill-pass">Self-Playing 3D Game</span>
            <span class="pill">Three.js + Web Audio</span>
            <span class="pill ${sc.isRef ? "pill-ref" : (sc.totalPassModes > 0 ? "pill-pass" : "pill-warn")}">${esc(tally)}</span>
            ${renderPromptCreditPill(firstMeta)}
          </div>
          <h3 class="card-title">${esc(headingPrefix ? `${headingPrefix}: ` : "")}Torchlight Depths (3D Isometric Game Benchmark)</h3>
          <p class="card-sub">Generated by <strong>${esc(t.model_name || t.target)}</strong> (${esc(t.hw_short || t.hardware || "")}) using the Torchlight Depths prompt by ${firstCredit ? `<a href="${esc(firstCredit.url)}" target="_blank" rel="noopener"><strong>${esc(firstCredit.handle)}</strong> on X</a>` : "@loktar00"}, audited live in headless Chrome for real-time FPS, attract-mode hero AI, <code>window.__game</code> API, first-input player handover, and zero console errors.</p>
        </div>
        <a class="btn btn-subtle btn-sm" href="#/modalities/games">Compare All Models &rarr;</a>
      </div>
      ${renderPromptCreditBanner(firstMeta)}
      ${gms.length > 1 ? renderDossierDemoStrip(t, gms) : ""}
      <div class="demo-compare-list">
        ${gms.map((dm, i) => renderDemoComparisonRow(t, { ...dm, kind: "game" }, {
          sceneIndex: gms.length > 1 ? i + 1 : 0,
          showSceneTitle: true,
          showPromptDrawer: true,
          hideDossierLink: true,
        })).join("")}
      </div>
    </section>`;
  }

  function renderGpuDemoCard(t, headingPrefix = "") {
    const raw = getTargetGpuShaders(t);
    if (!raw.length) return "";
    const dms = [...raw].sort((a, b) => demoSceneMeta(a.scene_id).order - demoSceneMeta(b.scene_id).order);
    const sc = scoreTargetAcrossSuite(t, dms);
    const tally = sc.isRef
      ? `${dms.length}/${dms.length} Reference`
      : `${sc.totalPassModes}/${sc.totalModes} first-shot pass · ${sc.totalRenderedModes}/${sc.totalModes} rendered`;
    return `<section class="card">
      <div class="card-header">
        <div>
          <div style="display:flex;gap:8px;margin-bottom:6px;flex-wrap:wrap">
            <span class="pill pill-pass">Real-Time GPU Shaders</span>
            <span class="pill ${sc.isRef ? "pill-ref" : (sc.totalPassModes > 0 ? "pill-pass" : "pill-warn")}">${esc(tally)}</span>
          </div>
          <h3 class="card-title">${esc(headingPrefix ? `${headingPrefix}: ` : "")}Real-Time WebGL2 GPU Shaders Suite</h3>
          <p class="card-sub">Generated by <strong>${esc(t.model_name || t.target)}</strong> (${esc(t.hw_short || t.hardware || "")}) and audited in headless Chrome WebGL2 across 8 timeline storyboard frames with zero external dependencies.</p>
        </div>
        <a class="btn btn-subtle btn-sm" href="#/modalities/demos">Compare All Models &rarr;</a>
      </div>
      ${renderDossierDemoStrip(t, dms)}
      <div class="demo-compare-list">
        ${dms.map((dm, i) => renderDemoComparisonRow(t, dm, {
          sceneIndex: i + 1,
          showSceneTitle: true,
          showPromptDrawer: true,
          hideDossierLink: true,
        })).join("")}
      </div>
    </section>`;
  }

  function renderVoxelCard(t, headingPrefix = "") {
    const raw = getTargetVoxels(t);
    if (!raw.length) return "";
    const vxs = [...raw].sort((a, b) => demoSceneMeta(a.scene_id).order - demoSceneMeta(b.scene_id).order);
    const sc = scoreTargetAcrossSuite(t, vxs);
    const tally = sc.isRef
      ? `${vxs.length}/${vxs.length} Reference`
      : `${sc.totalPassModes}/${sc.totalModes} first-shot pass · ${sc.totalRenderedModes}/${sc.totalModes} rendered`;
    return `<section class="card">
      <div class="card-header">
        <div>
          <div style="display:flex;gap:8px;margin-bottom:6px;flex-wrap:wrap">
            <span class="pill pill-pass">3D Voxel Qualification</span>
            <span class="pill ${sc.isRef ? "pill-ref" : (sc.totalPassModes > 0 ? "pill-pass" : "pill-warn")}">${esc(tally)}</span>
          </div>
          <h3 class="card-title">${esc(headingPrefix ? `${headingPrefix}: ` : "")}3D Voxel Dioramas &amp; Demoscene</h3>
          <p class="card-sub">Generated by <strong>${esc(t.model_name || t.target)}</strong> (${esc(t.hw_short || t.hardware || "")}) and audited in headless Chrome WebGL for clean textures, geometry overlap, and motion.</p>
        </div>
        <a class="btn btn-subtle btn-sm" href="#/modalities/voxel">Compare All Models &rarr;</a>
      </div>
      ${renderDossierDemoStrip(t, vxs)}
      <div class="demo-compare-list">
        ${vxs.map((vx, i) => renderDemoComparisonRow(t, vx, {
          sceneIndex: i + 1,
          showSceneTitle: true,
          showPromptDrawer: true,
          hideDossierLink: true,
        })).join("")}
      </div>
    </section>`;
  }

  /* ==========================================================================
     Image Generation Reference Gallery & Full-Resolution Lightbox
     ========================================================================== */

  let _lbSeq = 0;
  const _lbGroups = {};
  const _lbState = { items: [], idx: 0, zoomed: false, bound: false };

  function registerLightboxGroup(items) {
    const id = `ig_${++_lbSeq}`;
    _lbGroups[id] = items;
    return id;
  }

  function renderLightboxFrame() {
    const modal = document.getElementById("image-lightbox");
    if (!modal || !_lbState.items.length) return;
    const it = _lbState.items[_lbState.idx];
    const fullUrl = assetUrl(it.image_png);
    const imgEl = document.getElementById("img-lb-img");
    const modelEl = document.getElementById("img-lb-model");
    const titleEl = document.getElementById("img-lb-title");
    const counterEl = document.getElementById("img-lb-counter");
    const openEl = document.getElementById("img-lb-open");
    const pillsEl = document.getElementById("img-lb-pills");
    const promptRow = document.getElementById("img-lb-prompt-row");
    const promptEl = document.getElementById("img-lb-prompt");
    const copyBtn = document.getElementById("img-lb-copy-prompt");
    const prevBtn = document.getElementById("img-lb-prev");
    const nextBtn = document.getElementById("img-lb-next");
    const canvasEl = document.getElementById("img-lb-canvas");
    const zoomBtn = document.getElementById("img-lb-zoom");

    if (imgEl) {
      imgEl.src = fullUrl;
      imgEl.alt = `${it.model_name || it.target}: ${it.label || it.key}`;
    }
    if (modelEl) modelEl.textContent = it.model_name || it.target || "Image Model";
    if (titleEl) titleEl.textContent = `${it.label || it.key} (${it.key})`;
    if (counterEl) counterEl.textContent = _lbState.items.length > 1 ? `${_lbState.idx + 1} / ${_lbState.items.length}` : "";
    if (openEl) openEl.href = fullUrl;
    if (prevBtn) prevBtn.hidden = _lbState.items.length <= 1;
    if (nextBtn) nextBtn.hidden = _lbState.items.length <= 1;
    if (canvasEl) canvasEl.classList.toggle("is-zoomed", _lbState.zoomed);
    if (zoomBtn) zoomBtn.textContent = _lbState.zoomed ? "Fit Screen" : "1:1 Pixels";

    if (pillsEl) {
      const p = [];
      if (it.mode === "edit") p.push(`<span class="pill pill-draft">POST /v1/images/edits</span>`);
      else if (it.benchmark_id) p.push(`<span class="pill pill-info">Default Benchmark</span>`);
      if (it.dims && it.dims.length === 2) p.push(`<span class="pill mono">${it.dims[0]}x${it.dims[1]}</span>`);
      else if (it.size) p.push(`<span class="pill mono">${esc(it.size)}</span>`);
      if (it.steps) p.push(`<span class="pill mono">${it.steps} steps</span>`);
      if (it.sampler) p.push(`<span class="pill mono">${esc(it.sampler)}</span>`);
      if (it.guidance !== undefined && it.guidance !== null) p.push(`<span class="pill mono">guidance ${it.guidance}</span>`);
      if (it.seed !== undefined && it.seed !== null) p.push(`<span class="pill mono">seed ${it.seed}</span>`);
      if (it.s) p.push(`<span class="pill pill-pass mono">${fmt(it.s, 2)} s${it.s_per_step ? ` (${fmt(it.s_per_step, 3)} s/st)` : ""}</span>`);
      if (it.psnr_db !== undefined && it.psnr_db !== null) p.push(`<span class="pill pill-info mono">${fmt(it.psnr_db, 1)} dB PSNR${it.speedup ? ` · ${fmt(it.speedup, 2)}x` : ""}</span>`);
      if (it.repeat_identical === true) p.push(`<span class="pill pill-pass">Byte-Exact Repeat</span>`);
      if (it.stream_identical === true) p.push(`<span class="pill pill-pass">Stream Exact</span>`);
      if (it.sha256) p.push(`<span class="pill mono">sha256:${esc(it.sha256)}</span>`);
      if (it.bytes) p.push(`<span class="pill mono">${fmtBytes(it.bytes)}</span>`);
      pillsEl.innerHTML = p.join("");
    }
    if (promptRow && promptEl) {
      if (it.prompt) {
        promptRow.hidden = false;
        promptEl.textContent = it.prompt;
        if (copyBtn) copyBtn.dataset.copyRaw = it.prompt;
      } else {
        promptRow.hidden = true;
      }
    }
  }

  function openImageLightbox(items, startIdx) {
    if (!items || !items.length) return;
    initImageLightbox();
    _lbState.items = items;
    _lbState.idx = Math.max(0, Math.min(startIdx || 0, items.length - 1));
    _lbState.zoomed = false;
    const modal = document.getElementById("image-lightbox");
    if (!modal) return;
    modal.hidden = false;
    document.body.style.overflow = "hidden";
    renderLightboxFrame();
  }

  function closeImageLightbox() {
    const modal = document.getElementById("image-lightbox");
    if (!modal || modal.hidden) return;
    modal.hidden = true;
    document.body.style.overflow = "";
  }

  function stepImageLightbox(delta) {
    if (!_lbState.items.length) return;
    _lbState.idx = (_lbState.idx + delta + _lbState.items.length) % _lbState.items.length;
    _lbState.zoomed = false;
    renderLightboxFrame();
  }

  function initImageLightbox() {
    if (_lbState.bound) return;
    _lbState.bound = true;
    const modal = document.getElementById("image-lightbox");
    if (!modal) return;
    const closeBtn = document.getElementById("img-lb-close");
    const prevBtn = document.getElementById("img-lb-prev");
    const nextBtn = document.getElementById("img-lb-next");
    const zoomBtn = document.getElementById("img-lb-zoom");
    const copyBtn = document.getElementById("img-lb-copy-prompt");
    if (closeBtn) closeBtn.addEventListener("click", closeImageLightbox);
    if (prevBtn) prevBtn.addEventListener("click", () => stepImageLightbox(-1));
    if (nextBtn) nextBtn.addEventListener("click", () => stepImageLightbox(1));
    if (zoomBtn) {
      zoomBtn.addEventListener("click", () => {
        _lbState.zoomed = !_lbState.zoomed;
        renderLightboxFrame();
      });
    }
    if (copyBtn) {
      copyBtn.addEventListener("click", () => {
        if (copyBtn.dataset.copyRaw) copyText(copyBtn.dataset.copyRaw, copyBtn);
      });
    }
    modal.addEventListener("click", (e) => {
      if (e.target === modal) closeImageLightbox();
    });
    document.addEventListener("keydown", (e) => {
      if (modal.hidden) return;
      if (e.key === "Escape") {
        e.preventDefault();
        closeImageLightbox();
      } else if (e.key === "ArrowLeft") {
        e.preventDefault();
        stepImageLightbox(-1);
      } else if (e.key === "ArrowRight") {
        e.preventDefault();
        stepImageLightbox(1);
      }
    });
  }

  function collectImageGalleryItems(t, imagesObj) {
    if (!imagesObj || !imagesObj.cases) return [];
    const benchMap = (state.data && state.data.image_benchmarks) || {};
    const out = [];
    Object.entries(imagesObj.cases).forEach(([key, cv]) => {
      if (!cv || typeof cv !== "object") return;
      const bm = cv.benchmark_id ? benchMap[cv.benchmark_id] : null;
      const mode = cv.mode || (cv.edit_of ? "edit" : "generate");
      const group = mode === "edit" ? "edit" : (cv.benchmark_id ? "benchmark" : "ablation");
      out.push({
        key,
        label: cv.label || (bm && bm.title) || key,
        category: cv.category || (bm && bm.category) || (mode === "edit" ? "Image-to-Image Editing" : "Benchmark Case"),
        benchmark_id: cv.benchmark_id || null,
        benchmark_order: bm ? bm.order : 99,
        mode,
        edit_of: cv.edit_of || null,
        group,
        prompt: cv.prompt || (bm && bm.prompt) || "",
        size: cv.size || (Array.isArray(cv.dims) ? `${cv.dims[0]}x${cv.dims[1]}` : ""),
        dims: cv.dims || null,
        steps: cv.steps || null,
        sampler: cv.sampler || null,
        teacache: cv.teacache,
        cfg_stop: cv.cfg_stop,
        guidance: cv.guidance,
        seed: cv.seed,
        s: cv.s,
        s_per_step: cv.s_per_step,
        psnr_db: cv.psnr_db,
        mean_abs_diff: cv.mean_abs_diff,
        speedup: cv.speedup,
        repeat_s: cv.repeat_s,
        repeat_identical: cv.repeat_identical,
        stream_identical: cv.stream_identical,
        stream_previews: cv.stream_previews,
        sha256: cv.sha256 || "",
        bytes: cv.bytes || 0,
        status: cv.status,
        image_png: cv.image_png || null,
        thumb_webp: cv.thumb_webp || null,
        target: t ? t.target : "",
        model_name: t ? (t.model_name || t.target) : "",
        hw_short: t ? (t.hw_short || t.hardware || "") : "",
      });
    });
    return out;
  }

  function renderImageCaseTile(item, grpId, idx, opts = {}) {
    const thumbSrc = assetUrl(item.thumb_webp || item.image_png);
    const fullSrc = assetUrl(item.image_png);
    const badgeTop = opts.badgeOverride
      ? opts.badgeOverride
      : opts.showModelHeader
      ? `${item.model_name} (${item.hw_short || item.target})`
      : item.mode === "edit"
      ? "Image Edit"
      : item.benchmark_id
      ? "Default Benchmark"
      : (item.category || item.key);
    const pills = [];
    if (item.size) pills.push(`<span class="pill mono">${esc(item.size)}</span>`);
    if (item.steps) pills.push(`<span class="pill mono">${item.steps} st</span>`);
    if (item.sampler) pills.push(`<span class="pill mono">${esc(item.sampler)}</span>`);
    if (item.teacache) pills.push(`<span class="pill mono">tc ${item.teacache}</span>`);
    if (item.cfg_stop && item.cfg_stop < 1.0) pills.push(`<span class="pill mono">cfg ${item.cfg_stop}</span>`);
    if (item.psnr_db !== undefined && item.psnr_db !== null) {
      pills.push(`<span class="pill pill-info mono">${fmt(item.psnr_db, 1)} dB${item.speedup ? ` · ${fmt(item.speedup, 2)}x` : ""}</span>`);
    }
    if (item.repeat_identical === true) pills.push(`<span class="pill pill-pass">Exact Repeat</span>`);
    if (item.stream_identical === true) pills.push(`<span class="pill pill-pass">Stream Exact</span>`);

    return `<article class="img-case-card" data-img-cat="${esc(item.group)}">
      <button type="button" class="img-case-frame" data-img-lb-group="${esc(grpId)}" data-img-lb-idx="${idx}" title="Click to inspect full lossless PNG (${esc(item.size || "")})">
        <img src="${esc(thumbSrc)}" alt="${esc(item.model_name)}: ${esc(item.label)}" loading="lazy">
        <span class="img-case-badge-tl">${esc(badgeTop)}</span>
        <span class="img-case-badge-br">${item.s ? fmt(item.s, 2) + " s" : ""}${item.s_per_step ? ` &middot; ${fmt(item.s_per_step, 3)} s/st` : ""}</span>
      </button>
      <div class="img-case-body">
        <div class="img-case-head">
          <div>
            <div class="img-case-title">${esc(opts.showModelHeader ? item.model_name : item.label)}</div>
            <div class="img-case-cat">${esc(opts.showModelHeader ? `${item.key} · ${item.hw_short || item.target}` : `${item.category} · ${item.key}`)}</div>
          </div>
          ${opts.showModelHeader ? `<a class="btn btn-subtle btn-xs" href="#/target/${encodeURIComponent(item.target)}">Dossier</a>` : ""}
        </div>
        <div class="img-case-pills">${pills.join("")}</div>
        ${!opts.hidePrompt && item.prompt ? `<div class="img-case-prompt">${esc(item.prompt)}</div>` : ""}
        <div class="img-case-foot">
          <span>${item.sha256 ? `sha256:${esc(item.sha256)}` : ""}${item.seed !== undefined && item.seed !== null ? ` · seed ${item.seed}` : ""}</span>
          <div style="display:inline-flex;gap:6px;align-items:center">
            ${!opts.hidePrompt && item.prompt ? `<button type="button" class="btn btn-subtle btn-xs" data-copy-raw="${esc(item.prompt)}">Copy Prompt</button>` : ""}
            <a class="btn btn-subtle btn-xs" href="${esc(fullSrc)}" target="_blank" rel="noopener">PNG</a>
          </div>
        </div>
      </div>
    </article>`;
  }

  function collectVideoGalleryItems(t, videosObj) {
    if (!videosObj || !videosObj.cases) return [];
    const benchMap = (state.data && state.data.video_benchmarks) || {};
    const items = [];
    Object.entries(videosObj.cases).forEach(([key, cv]) => {
      if (!cv || typeof cv !== "object") return;
      const bp = cv.benchmark_id ? benchMap[cv.benchmark_id] : null;
      items.push({
        key,
        target: t ? t.target : "",
        model_name: t ? t.model_name : "",
        hw_short: t ? t.hw_short : "",
        benchmark_id: cv.benchmark_id || "",
        order: bp ? bp.order : (cv.kind === "demo" ? 50 : 99),
        kind: cv.kind || (bp ? bp.kind : "qual"),
        label: cv.label || (bp ? bp.title : key),
        category: cv.category || (bp ? bp.category : "Audio-Video"),
        prompt: cv.prompt || (bp ? bp.prompt : ""),
        size: cv.size || (cv.width && cv.height ? `${cv.width}x${cv.height}` : ""),
        frames: cv.nb_frames || cv.frames || null,
        fps: cv.fps || 24,
        duration_s: cv.duration_s || null,
        seed: cv.seed,
        s: cv.s,
        video_codec: cv.video_codec || "",
        audio_codec: cv.audio_codec || "",
        sample_rate: cv.sample_rate || 0,
        channels: cv.channels || 0,
        mean_volume_db: cv.mean_volume_db,
        max_volume_db: cv.max_volume_db,
        bytes: cv.bytes || 0,
        sha256: cv.sha256 || "",
        repeat_identical: cv.repeat_identical,
        repeat_psnr_db: cv.repeat_psnr_db,
        repeat_s: cv.repeat_s,
        video_mp4: cv.video_mp4 || "",
        web_mp4: cv.web_mp4 || "",
        poster_png: cv.poster_png || "",
        poster_webp: cv.poster_webp || "",
      });
    });
    items.sort((a, b) => a.order - b.order || a.key.localeCompare(b.key));
    return items;
  }

  function renderVideoCaseTile(it, opts = {}) {
    const playRel = it.web_mp4 || it.video_mp4;
    const rawRel = it.video_mp4;
    const posterRel = it.poster_webp || it.poster_png;
    const codecText = [it.video_codec, it.audio_codec].filter(Boolean).join("+").toUpperCase();
    const audioText = it.sample_rate ? `${Math.round(it.sample_rate / 1000)} kHz ${it.channels === 2 ? "stereo" : it.channels + "ch"}` : "";
    const pills = [];
    if (opts.targetBadge) pills.push(`<span class="pill pill-info">${esc(opts.targetBadge)}</span>`);
    pills.push(`<span class="pill ${it.kind === "demo" ? "pill-draft" : "pill-pass"}">${it.kind === "demo" ? "Showcase Demo" : "Qual Clip"}</span>`);
    if (it.size) pills.push(`<span class="pill mono">${esc(it.size)} &middot; ${it.frames || "?"}f</span>`);
    if (it.s) pills.push(`<span class="pill mono" style="font-weight:700">${fmt(it.s, 2)} s</span>`);
    if (codecText) pills.push(`<span class="pill mono">${esc(codecText)}</span>`);
    if (audioText) pills.push(`<span class="pill mono">${esc(audioText)}</span>`);
    if (it.repeat_identical === true) pills.push(`<span class="pill pill-pass">repeat exact</span>`);
    else if (it.repeat_psnr_db) pills.push(`<span class="pill pill-info">repeat ${fmt(it.repeat_psnr_db, 1)} dB</span>`);

    return `<article class="vid-case-card">
      <div class="vid-case-player-wrap">
        <video class="vid-case-player" controls playsinline preload="metadata"${posterRel ? ` poster="${esc(assetUrl(posterRel))}"` : ""}>
          ${playRel ? `<source src="${esc(assetUrl(playRel))}" type="video/mp4">` : ""}
          ${rawRel && rawRel !== playRel ? `<source src="${esc(assetUrl(rawRel))}" type="video/mp4">` : ""}
        </video>
      </div>
      <div class="vid-case-body">
        <div style="display:flex;justify-content:space-between;align-items:flex-start;gap:8px">
          <div>
            <div style="font-weight:700;font-size:14px">${esc(it.label)}</div>
            <div class="mono" style="font-size:11px;color:var(--ink-muted)">${esc(it.category)}${it.seed !== undefined ? ` &middot; seed ${it.seed}` : ""}${it.mean_volume_db !== undefined ? ` &middot; audio ${fmt(it.mean_volume_db, 1)} dB` : ""}</div>
          </div>
        </div>
        <div style="display:flex;flex-wrap:wrap;gap:5px">${pills.join("")}</div>
        ${!opts.hidePrompt && it.prompt ? `<div class="vid-case-prompt">${esc(it.prompt)}</div>` : ""}
        <div class="vid-case-actions">
          ${rawRel ? `<a class="btn btn-subtle btn-xs" href="${esc(assetUrl(rawRel))}" download>Download Raw MP4${it.bytes ? ` (${fmtBytes(it.bytes)})` : ""}</a>` : ""}
          ${it.poster_png ? `<a class="btn btn-subtle btn-xs" href="${esc(assetUrl(it.poster_png))}" target="_blank" rel="noopener">Poster PNG</a>` : ""}
          ${it.prompt ? `<button type="button" class="btn btn-subtle btn-xs" data-copy-raw="${esc(it.prompt)}">Copy Prompt</button>` : ""}
        </div>
      </div>
    </article>`;
  }

  function renderVideoGalleryCard(t, headingPrefix = "", opts = {}) {
    const vd = t && t.videos;
    if (!vd || !vd.cases) return "";
    const allItems = collectVideoGalleryItems(t, vd);
    const playableItems = allItems.filter((it) => it.video_mp4);
    if (!allItems.length) return "";
    const refusals = Object.entries(vd.refusals || {});
    const refOk = refusals.filter(([, v]) => v && v.status === v.expected).length;

    return `<section class="card">
      <div class="card-header">
        <div>
          <div style="display:flex;gap:8px;margin-bottom:6px;flex-wrap:wrap">
            <span class="pill pill-pass">Playable Audio-Video Gallery</span>
            <span class="pill pill-info">${playableItems.length} MP4 ${playableItems.length === 1 ? "clip" : "clips"}</span>
            ${vd.base_s ? `<span class="pill mono">${esc(vd.base_label || "512x320 25f")}: ${fmt(vd.base_s, 2)} s</span>` : ""}
            ${vd.demo_s ? `<span class="pill pill-draft">Demo ${esc(vd.demo_label || "768x512 49f")}: ${fmt(vd.demo_s, 2)} s</span>` : ""}
            ${refusals.length ? `<span class="pill ${refOk === refusals.length ? "pill-pass" : "pill-fail"}">Refusals ${refOk}/${refusals.length}</span>` : ""}
          </div>
          <h3 class="card-title">${esc(headingPrefix ? `${headingPrefix}: ` : "")}Qualification &amp; Demo Videos</h3>
          <p class="card-sub">Verified MP4 outputs with synchronized 48 kHz stereo AAC audio from run <code>${esc(vd.run || "")}</code> on <strong>${esc(t.hw_short || t.hardware || "")}</strong>.</p>
        </div>
        ${!opts.hideCompareBtn ? `<a class="btn btn-subtle btn-sm" href="#/modalities/video">Compare All Video Platforms &rarr;</a>` : ""}
      </div>

      ${playableItems.length ? `
        <div class="vid-gallery-grid">
          ${playableItems.map((it) => renderVideoCaseTile(it)).join("")}
        </div>
      ` : `<p class="card-sub">Video metrics recorded without archived MP4 files.</p>`}

      <details class="voxel-details" style="margin-top:16px">
        <summary>Complete Video Telemetry &amp; API Refusal Table (${allItems.length} cases${refusals.length ? `, ${refOk}/${refusals.length} refusals` : ""})</summary>
        <div style="padding:12px 0 4px">
          <div class="table-wrap">
            <table class="data-table">
              <thead>
                <tr>
                  <th>Case</th>
                  <th>Kind</th>
                  <th>Size</th>
                  <th class="num">Frames</th>
                  <th class="num">Wall (s)</th>
                  <th>Codecs</th>
                  <th>Audio</th>
                  <th>Determinism</th>
                  <th>SHA-256</th>
                </tr>
              </thead>
              <tbody>
                ${allItems
                  .map((it) => {
                    const codecs = [it.video_codec, it.audio_codec].filter(Boolean).join("+") || "-";
                    const aud = it.sample_rate ? `${Math.round(it.sample_rate / 1000)}k/${it.channels}ch${it.mean_volume_db !== undefined ? ` (${fmt(it.mean_volume_db, 1)} dB)` : ""}` : "-";
                    const det = it.repeat_identical === true
                      ? `<span class="pill pill-pass">repeat exact (${fmt(it.repeat_s, 2)} s)</span>`
                      : (it.repeat_psnr_db ? `<span class="pill pill-info">${fmt(it.repeat_psnr_db, 1)} dB</span>` : `<span class="delta-neu">-</span>`);
                    return `<tr>
                      <td><div style="font-weight:600">${esc(it.label)}</div><div class="mono" style="font-size:11px;color:var(--ink-muted)">${esc(it.key)}</div></td>
                      <td><span class="pill">${esc(it.kind)}</span></td>
                      <td class="mono">${esc(it.size || "-")}</td>
                      <td class="num mono">${it.frames ?? "-"}</td>
                      <td class="num mono" style="font-weight:700">${it.s ? fmt(it.s, 2) + " s" : "-"}</td>
                      <td class="mono">${esc(codecs)}</td>
                      <td class="mono">${esc(aud)}</td>
                      <td>${det}</td>
                      <td class="mono" style="font-size:11px;color:var(--ink-muted)">${esc(it.sha256 || "-")}</td>
                    </tr>`;
                  })
                  .join("")}
              </tbody>
            </table>
          </div>
          ${refusals.length ? `
            <div style="margin-top:12px;display:flex;flex-wrap:wrap;gap:6px;align-items:center">
              <span class="mono" style="font-size:11.5px;color:var(--ink-muted)">API Refusals:</span>
              ${refusals.map(([rk, rv]) => `<span class="pill ${rv && rv.status === rv.expected ? "pill-pass" : "pill-fail"}" title="${esc((rv && rv.message) || "")}">${esc(rk)}: HTTP ${rv ? rv.status : "?"}</span>`).join("")}
            </div>
          ` : ""}
        </div>
      </details>
    </section>`;
  }

  function renderRunVideoStrip(t, runObj) {
    if (!runObj || !runObj.videos || !runObj.videos.cases) return "";
    const items = collectVideoGalleryItems(t, runObj.videos).filter((it) => it.video_mp4);
    if (!items.length) return "";
    return `<div>
      <div class="kpi-label" style="margin-bottom:6px">Generated Qualification &amp; Demo Videos (${items.length})</div>
      <div class="vid-gallery-grid">
        ${items.map((it) => renderVideoCaseTile(it, { hidePrompt: true })).join("")}
      </div>
    </div>`;
  }

  function renderImageGalleryCard(t, headingPrefix = "", opts = {}) {
    const im = t && t.images;
    if (!im || !im.cases) return "";
    const allItems = collectImageGalleryItems(t, im);
    const visualItems = allItems.filter((it) => it.image_png);
    if (!allItems.length) return "";
    const benchCount = visualItems.filter((it) => it.group === "benchmark").length;
    const editItems = visualItems.filter((it) => it.group === "edit");
    const ablationCount = visualItems.filter((it) => it.group === "ablation").length;
    const activeCats = [
      benchCount ? { id: "benchmark", label: `Default Benchmarks (${benchCount})` } : null,
      editItems.length ? { id: "edit", label: `Image Edits (${editItems.length})` } : null,
      ablationCount ? { id: "ablation", label: `Sampler / Speed Sweeps (${ablationCount})` } : null,
    ].filter(Boolean);
    const grpId = registerLightboxGroup(visualItems);
    const galUid = `igal_${++_lbSeq}`;

    const editPairsHtml = editItems
      .map((ed) => {
        const srcItem = visualItems.find((it) => it.key === ed.edit_of);
        if (!srcItem) return "";
        const pairGrp = registerLightboxGroup([srcItem, ed]);
        return `<div class="img-edit-showcase">
          <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap">
            <div style="display:flex;align-items:center;gap:8px;flex-wrap:wrap">
              <span class="pill pill-draft">Image-to-Image Edit</span>
              <strong>${esc(ed.label || ed.key)}</strong>
              <span class="mono" style="font-size:11.5px;color:var(--ink-muted)">${esc(ed.size || "")} &middot; ${ed.steps || "?"} steps &middot; ${fmt(ed.s, 2)} s</span>
            </div>
            ${ed.prompt ? `<button type="button" class="btn btn-subtle btn-xs" data-copy-raw="${esc(ed.prompt)}">Copy Edit Prompt</button>` : ""}
          </div>
          ${ed.prompt ? `<div class="img-compare-prompt-box" style="margin-top:10px;margin-bottom:0"><div><strong style="color:var(--ink)">Edit Prompt:</strong> ${esc(ed.prompt)}</div></div>` : ""}
          <div class="img-edit-pair">
            ${renderImageCaseTile(srcItem, pairGrp, 0, { badgeOverride: "INPUT (Source)", hidePrompt: true })}
            <div class="img-edit-arrow" aria-hidden="true">&rarr;</div>
            ${renderImageCaseTile(ed, pairGrp, 1, { badgeOverride: "EDITED OUTPUT", hidePrompt: true })}
          </div>
        </div>`;
      })
      .join("");

    const refusals = Object.entries(im.refusals || {});
    const refOk = refusals.filter(([, v]) => v && v.status === v.expected).length;

    return `<section class="card" data-img-gallery-root="${esc(galUid)}">
      <div class="card-header">
        <div>
          <div style="display:flex;gap:8px;margin-bottom:6px;flex-wrap:wrap">
            <span class="pill pill-pass">Benchmark Test Images</span>
            <span class="pill pill-info">${visualItems.length} reference ${visualItems.length === 1 ? "PNG" : "PNGs"}</span>
            ${im.base_label && (im.base_s || im.euler_50_s) ? `<span class="pill mono">${esc(im.base_label)}: ${fmt(im.base_s || im.euler_50_s, 2)} s</span>` : ""}
            ${editItems.length ? `<span class="pill pill-draft">Native /v1/images/edits</span>` : ""}
            ${refusals.length ? `<span class="pill ${refOk === refusals.length ? "pill-pass" : "pill-fail"}">Refusals ${refOk}/${refusals.length}</span>` : ""}
          </div>
          <h3 class="card-title">${esc(headingPrefix ? `${headingPrefix}: ` : "")}Default Benchmark Image Gallery</h3>
          <p class="card-sub">Verified reference outputs from run <code>${esc(im.run || "")}</code> on <strong>${esc(t.hw_short || t.hardware || "")}</strong>. Click any image to open full lossless 1:1 pixels, exact prompt, seed, and SHA-256 verification.</p>
        </div>
        ${!opts.hideCompareBtn ? `<a class="btn btn-subtle btn-sm" href="#/modalities/image">Compare All Image Models &rarr;</a>` : ""}
      </div>

      ${editPairsHtml}

      ${activeCats.length > 1 ? `
        <div class="img-filter-bar" role="tablist" aria-label="Filter benchmark images">
          <button type="button" class="img-filter-btn active" data-img-filter="all" data-img-gallery="${esc(galUid)}">All (${visualItems.length})</button>
          ${activeCats.map((c) => `<button type="button" class="img-filter-btn" data-img-filter="${esc(c.id)}" data-img-gallery="${esc(galUid)}">${esc(c.label)}</button>`).join("")}
        </div>
      ` : ""}

      ${visualItems.length ? `
        <div class="img-gallery-grid" data-img-grid="${esc(galUid)}">
          ${visualItems.map((it, idx) => renderImageCaseTile(it, grpId, idx)).join("")}
        </div>
      ` : `<p class="card-sub">Image metrics recorded without archived PNG files.</p>`}

      <details class="voxel-details" style="margin-top:16px">
        <summary>Complete Image Benchmark Telemetry &amp; API Refusal Table (${allItems.length} cases${refusals.length ? `, ${refOk}/${refusals.length} refusals` : ""})</summary>
        <div style="padding:12px 0 4px">
          <div class="table-wrap">
            <table class="data-table">
              <thead>
                <tr>
                  <th>Case</th>
                  <th>Mode</th>
                  <th>Size</th>
                  <th class="num">Steps</th>
                  <th class="num">Wall (s)</th>
                  <th class="num">s / Step</th>
                  <th>Quality / Determinism</th>
                  <th>SHA-256</th>
                </tr>
              </thead>
              <tbody>
                ${allItems
                  .map((it) => {
                    const q = [];
                    if (it.psnr_db !== undefined && it.psnr_db !== null) q.push(`<span class="pill pill-info">${fmt(it.psnr_db, 1)} dB${it.speedup ? ` (${fmt(it.speedup, 2)}x)` : ""}</span>`);
                    if (it.repeat_identical === true) q.push(`<span class="pill pill-pass">repeat exact (${fmt(it.repeat_s, 2)} s)</span>`);
                    else if (it.repeat_identical === false) q.push(`<span class="pill pill-fail">repeat diff</span>`);
                    if (it.stream_identical === true) q.push(`<span class="pill pill-pass">stream exact (${it.stream_previews || 0} prev)</span>`);
                    if (it.edit_of) q.push(`<span class="pill pill-draft">edit of ${esc(it.edit_of)}</span>`);
                    return `<tr>
                      <td>
                        <div style="font-weight:600">${esc(it.label)}</div>
                        <div class="mono" style="font-size:11px;color:var(--ink-muted)">${esc(it.key)}${it.sampler ? ` · ${esc(it.sampler)}` : ""}</div>
                      </td>
                      <td><span class="pill">${esc(it.mode)}</span></td>
                      <td class="mono">${esc(it.size || "-")}</td>
                      <td class="num mono">${it.steps ?? "-"}</td>
                      <td class="num mono" style="font-weight:700">${it.s ? fmt(it.s, 2) + " s" : "-"}</td>
                      <td class="num mono">${it.s_per_step ? fmt(it.s_per_step, 3) : "-"}</td>
                      <td><div style="display:flex;flex-wrap:wrap;gap:4px">${q.join("") || `<span class="delta-neu">-</span>`}</div></td>
                      <td class="mono" style="font-size:11px;color:var(--ink-muted)">${esc(it.sha256 || "-")}</td>
                    </tr>`;
                  })
                  .join("")}
              </tbody>
            </table>
          </div>
          ${refusals.length ? `
            <div style="margin-top:12px;display:flex;flex-wrap:wrap;gap:6px;align-items:center">
              <span class="mono" style="font-size:11.5px;color:var(--ink-muted)">API Refusals:</span>
              ${refusals.map(([rk, rv]) => `<span class="pill ${rv && rv.status === rv.expected ? "pill-pass" : "pill-fail"}" title="${esc((rv && rv.message) || "")}">${esc(rk)}: HTTP ${rv ? rv.status : "?"}</span>`).join("")}
            </div>
          ` : ""}
        </div>
      </details>
    </section>`;
  }

  function renderRunImageStrip(t, runObj) {
    if (!runObj || !runObj.images || !runObj.images.cases) return "";
    const items = collectImageGalleryItems(t, runObj.images).filter((it) => it.image_png);
    if (!items.length) return "";
    const grpId = registerLightboxGroup(items);
    return `<div>
      <div class="kpi-label" style="margin-bottom:6px">Generated Reference Images (${items.length})</div>
      <div class="img-run-strip">
        ${items
          .map((it, idx) => `<button type="button" class="img-run-thumb-btn" data-img-lb-group="${esc(grpId)}" data-img-lb-idx="${idx}" title="${esc(it.label)} (${fmt(it.s, 2)} s)">
            <img src="${esc(assetUrl(it.thumb_webp || it.image_png))}" alt="${esc(it.label)}" loading="lazy">
            <span class="img-run-thumb-cap">${esc(it.key)}</span>
          </button>`)
          .join("")}
      </div>
    </div>`;
  }

  function bindImageGallery(container) {
    if (!container) return;
    container.querySelectorAll("[data-img-lb-group]").forEach((btn) => {
      if (btn.dataset.imgLbBound) return;
      btn.dataset.imgLbBound = "1";
      btn.addEventListener("click", (e) => {
        e.preventDefault();
        e.stopPropagation();
        const grp = _lbGroups[btn.dataset.imgLbGroup];
        const idx = Number(btn.dataset.imgLbIdx || 0);
        if (grp && grp.length) openImageLightbox(grp, idx);
      });
    });
    container.querySelectorAll("[data-img-filter]").forEach((btn) => {
      if (btn.dataset.imgFilterBound) return;
      btn.dataset.imgFilterBound = "1";
      btn.addEventListener("click", () => {
        const galId = btn.dataset.imgGallery;
        const cat = btn.dataset.imgFilter;
        const root = container.querySelector(`[data-img-gallery-root="${galId}"]`) || container;
        root.querySelectorAll(`[data-img-filter][data-img-gallery="${galId}"]`).forEach((b) => {
          b.classList.toggle("active", b === btn);
        });
        const grid = root.querySelector(`[data-img-grid="${galId}"]`);
        if (!grid) return;
        grid.querySelectorAll("[data-img-cat]").forEach((card) => {
          card.hidden = cat !== "all" && card.dataset.imgCat !== cat;
        });
      });
    });
  }

  async function renderTargetDossier(app, targetId, runId, params) {
    const t = state.byId[targetId];
    if (!t) {
      app.innerHTML = `<div class="card"><h3>Target not found: ${esc(targetId)}</h3><p><a href="#/leaderboard">&larr; Back to Leaderboard</a></p></div>`;
      return;
    }
    const targetRunId = runId || (params && params.get("run")) || null;
    const targetCheck = (params && params.get("check")) || null;

    app.innerHTML = `<div class="loading-shell"><div class="spinner"></div><p>Loading full run history for <code>${esc(targetId)}</code>...</p></div>`;

    let detail = state.detailCache[targetId];
    if (!detail) {
      try {
        const resp = await fetch(assetUrl(`data/targets/${encodeURIComponent(targetId)}.json`), { cache: "no-cache" });
        if (resp.ok) {
          detail = await resp.json();
          state.detailCache[targetId] = detail;
        }
      } catch (e) {
        console.error(e);
      }
    }
    const runs = detail ? detail.runs : [];
    const inCmp = state.compareIds.includes(targetId);

    const caps = [];
    if (t.served && t.served.context_length) caps.push(`<span class="pill pill-info">${t.served.context_length.toLocaleString()} ctx</span>`);
    if (t.served && t.served.vision) caps.push(`<span class="pill pill-pass">vision</span>`);
    if (t.served && t.served.speech) caps.push(`<span class="pill pill-draft">speech</span>`);
    if (t.served && t.served.reasoning) caps.push(`<span class="pill">reasoning</span>`);
    if (t.served && t.served.structures) caps.push(`<span class="pill">structured grammars</span>`);
    if (t.served && t.served.prompt_cache) caps.push(`<span class="pill">prompt cache</span>`);
    if (t.served && t.served.tools) caps.push(`<span class="pill">tools</span>`);
    if (t.served && t.served.greedy_only) caps.push(`<span class="pill pill-warn">greedy only</span>`);

    const c1 = t.ruler && t.ruler.c1 ? t.ruler.c1 : null;
    const suiteOffKeys = Object.keys(t.suite_off || {}).sort(
      (a, b) => (state.data.meta.suite_order.indexOf(a) + 1 || 99) - (state.data.meta.suite_order.indexOf(b) + 1 || 99)
    );
    const suiteThinkKeys = Object.keys(t.suite_thinking || {});

    const renderScorecards = (scObj, keys) =>
      `<div class="scorecard-grid">
        ${keys
          .map((k) => {
            const v = scObj[k];
            const barCol = v.pct >= 90 ? "var(--c-pass)" : v.pct >= 75 ? "var(--c-m5)" : v.pct >= 55 ? "var(--c-spark)" : "var(--c-fail)";
            return `<div class="scorecard">
              <div class="scorecard-top">
                <span class="scorecard-name">${esc(k)}</span>
                <span class="scorecard-pct">${fmt(v.pct, 1)}%</span>
              </div>
              <div class="scorecard-bar"><div class="scorecard-bar-fill" style="width:${Math.min(100, v.pct)}%;background:${barCol}"></div></div>
              <div class="scorecard-sub"><span>${v.passed}/${v.cases}</span><span>${esc(v.date)}</span></div>
            </div>`;
          })
          .join("")}
      </div>`;

    const checkEntries = Object.entries(t.latest_checks || {});
    const headline = targetHeadlineSpeed(t);
    const spMinT = specMinTtft(t.speculative);
    const ttftVal =
      t.modality === "speech" && t.speech && t.speech.best_ttfb !== null ? t.speech.best_ttfb
      : t.modality === "ocr" && t.ocr && t.ocr.ttft_min !== null ? t.ocr.ttft_min
      : c1 && c1.ttft_min !== null ? c1.ttft_min
      : spMinT;
    const logicOff = t.logic && t.logic.off ? t.logic.off : null;
    const logicTh = t.logic && t.logic.thinking ? t.logic.thinking : null;

    app.innerHTML = `<div class="view-enter">
      <section class="dossier-hero">
        <div class="breadcrumb">
          <a href="#/models">Models</a> / ${t.family_slug ? `<a href="#/models/${encodeURIComponent(t.family_slug)}">${esc(t.family)}</a> / ` : ""}<span class="mono">${esc(t.target)}</span>
        </div>
        <div class="dossier-title-row">
          <div>
            <h1>${esc(t.model_name)}</h1>
            <p class="dossier-desc">${esc(t.description || `Measured target ${t.target} served as ${t.served_model || t.model_name}.`)}</p>
            <div class="cap-row">
              ${hwBadge(t)}
              ${t.weights ? wtBadge(t.weights) : ""}
              ${t.weights && t.weights.params ? `<span class="pill">${esc(t.weights.params)} params</span>` : ""}
              ${t.weights && t.weights.weight_gib !== null && t.weights.weight_gib !== undefined ? `<span class="pill" title="${esc(t.weights.note || "Resident model weights")}">weights: ${esc(fmtGib(t.weights.weight_gib))}</span>` : ""}
              ${t.weights && t.weights.disk_gib !== null && t.weights.disk_gib !== undefined ? `<span class="pill" title="${esc(t.weights.note || "Total on-disk storage space")}">disk: ${esc(fmtGib(t.weights.disk_gib))}</span>` : ""}
              <span class="pill">${esc(t.engine)}</span>
              ${t.recipe_url ? recipePill(t.recipe_url, t.recipe_repo, t.recipe_repo) : ""}
              ${t.served_model ? `<span class="pill">model: ${esc(t.served_model)}</span>` : ""}
              ${caps.join("")}
            </div>
          </div>
          <div style="display:flex;gap:8px;flex-wrap:wrap">
            ${recipeBtn(t.recipe_url, t.recipe_repo, "GitHub Recipe", "btn btn-primary")}
            <button type="button" class="btn copy-link-btn" data-copy-link="target/${esc(t.target)}/">${LINK_SVG} Copy target link</button>
            <button type="button" class="btn ${inCmp ? "btn-primary" : ""}" id="dossier-cmp-btn">${inCmp ? "In Comparator" : "+ Add to Comparator"}</button>
            <a href="${mirrorEnabled() ? assetUrl(`raw/recipe-harness/stats/${encodeURIComponent(t.target)}.md`) : `https://github.com/cantkow/recipe-harness/blob/main/stats/${encodeURIComponent(t.target)}.md`}" target="_blank" rel="noopener" class="btn">Raw Ledger (.md)</a>
          </div>
        </div>
      </section>

      <section class="kpi-grid">
        ${t.modality === "video" && t.videos ? (() => {
          const vd = t.videos;
          const refVals = Object.values(vd.refusals || {});
          const refOk = refVals.filter((v) => v && v.status === v.expected).length;
          return `
        <div class="kpi-card">
          <span class="kpi-label">Qual Clip Latency</span>
          <span class="kpi-value" style="color:${C.hwColor(t.hw_key)}">${vd.base_s ? fmt(vd.base_s, 2) + `<span class="kpi-unit">s</span>` : "-"}</span>
          <span class="kpi-sub">${esc(vd.base_label || "512x320 25f")}</span>
        </div>
        <div class="kpi-card">
          <span class="kpi-label">Showcase Demo</span>
          <span class="kpi-value" style="color:var(--c-draft)">${vd.demo_s ? fmt(vd.demo_s, 2) + `<span class="kpi-unit">s</span>` : "-"}</span>
          <span class="kpi-sub">${esc(vd.demo_label || "768x512 49f")}</span>
        </div>
        <div class="kpi-card">
          <span class="kpi-label">Playable Clips</span>
          <span class="kpi-value" style="color:var(--c-m5)">${vd.gallery_count || 0}<span class="kpi-unit">MP4s</span></span>
          <span class="kpi-sub">48 kHz stereo AAC audio</span>
        </div>
        <div class="kpi-card">
          <span class="kpi-label">Video Gates</span>
          <span class="kpi-value" style="color:var(--c-pass)">${vd.cases_passed}/${vd.cases_total}</span>
          <span class="kpi-sub">${refVals.length ? `refusals ${refOk}/${refVals.length} PASS` : "all cases verified"}</span>
        </div>
        <div class="kpi-card">
          <span class="kpi-label">Ledger History</span>
          <span class="kpi-value">${t.runs_count}<span class="kpi-unit">${t.runs_count === 1 ? "run" : "runs"}</span></span>
          <span class="kpi-sub">${esc(t.first_date)} to ${esc(t.last_date)}</span>
        </div>`;
        })() : t.modality === "image" && t.images ? (() => {
          const im = t.images;
          const bS = im.base_s || im.euler_50_s;
          const fS = im.best_1024_s || bS;
          const refVals = Object.values(im.refusals || {});
          const refOk = refVals.filter((v) => v && v.status === v.expected).length;
          return `
        <div class="kpi-card">
          <span class="kpi-label">Default 1024px</span>
          <span class="kpi-value" style="color:${C.hwColor(t.hw_key)}">${bS ? fmt(bS, 2) + `<span class="kpi-unit">s</span>` : "-"}</span>
          <span class="kpi-sub">${esc(im.base_label || "1024x1024")}</span>
        </div>
        <div class="kpi-card">
          <span class="kpi-label">Fastest 1024px</span>
          <span class="kpi-value">${fS ? fmt(fS, 2) + `<span class="kpi-unit">s</span>` : "-"}</span>
          <span class="kpi-sub">${fS && bS && fS < bS ? `${fmt(bS / fS, 2)}x faster preset` : "default quality mode"}</span>
        </div>
        <div class="kpi-card">
          <span class="kpi-label">Step Latency</span>
          <span class="kpi-value">${im.s_per_step ? fmt(im.s_per_step, 3) + `<span class="kpi-unit">s/step</span>` : "-"}</span>
          <span class="kpi-sub">${im.base_steps ? `${im.base_steps} denoising steps` : "per denoising step"}</span>
        </div>
        <div class="kpi-card">
          <span class="kpi-label">Reference Gallery</span>
          <span class="kpi-value" style="color:var(--c-draft)">${im.gallery_count || 0}<span class="kpi-unit">PNGs</span></span>
          <span class="kpi-sub">${im.edit_supported ? "T2I + /v1/images/edits" : "text-to-image gallery"}</span>
        </div>
        <div class="kpi-card">
          <span class="kpi-label">Image Gates</span>
          <span class="kpi-value" style="color:var(--c-pass)">${im.cases_passed}/${im.cases_total}</span>
          <span class="kpi-sub">${refVals.length ? `refusals ${refOk}/${refVals.length} PASS` : "all cases verified"}</span>
        </div>
        ${t.weights ? `
        <div class="kpi-card">
          <span class="kpi-label">Weights &amp; Disk Storage</span>
          <span class="kpi-value">${t.weights.weight_gib !== null && t.weights.weight_gib !== undefined ? esc(fmtGib(t.weights.weight_gib)) : esc(t.weights.type_short || "-")}</span>
          <span class="kpi-sub">${esc(t.weights.type || "")}${t.weights.disk_gib !== null && t.weights.disk_gib !== undefined ? ` &middot; ${esc(fmtGib(t.weights.disk_gib))} on disk` : ""}</span>
        </div>` : ""}
        <div class="kpi-card">
          <span class="kpi-label">Ledger History</span>
          <span class="kpi-value">${t.runs_count}<span class="kpi-unit">${t.runs_count === 1 ? "run" : "runs"}</span></span>
          <span class="kpi-sub">${esc(t.first_date)} to ${esc(t.last_date)}</span>
        </div>`;
        })() : `
        <div class="kpi-card">
          <span class="kpi-label">1-Stream Headline</span>
          <span class="kpi-value" style="color:${C.hwColor(t.hw_key)}">${
            headline ? fmt(headline.value, t.modality === "ocr" ? 0 : 1) + `<span class="kpi-unit">${esc(headline.unit)}</span>` : "-"
          }</span>
          <span class="kpi-sub">${esc(headline ? headline.sub : t.modality)}</span>
        </div>
        <div class="kpi-card">
          <span class="kpi-label">Peak Aggregate</span>
          <span class="kpi-value">${
            t.modality === "speech" && t.speech && t.speech.peak_conc_rt ? fmt(t.speech.peak_conc_rt, 1) + `<span class="kpi-unit">x RT</span>`
            : t.modality === "ocr" && t.ocr && t.ocr.conc_max ? fmt(t.ocr.conc_max, 0) + `<span class="kpi-unit">tok/s</span>`
            : t.ruler && t.ruler.peak_agg ? fmt(t.ruler.peak_agg, 1) + `<span class="kpi-unit">tok/s</span>`
            : t.speculative && t.speculative.plain_tps ? fmt(t.speculative.plain_tps, 1) + `<span class="kpi-unit">tok/s</span>`
            : "-"
          }</span>
          <span class="kpi-sub">${
            t.ruler && t.ruler.peak_c ? `at c=${t.ruler.peak_c} streams`
            : t.speculative && t.speculative.plain_tps ? "undrafted baseline (draft=false)"
            : "single stream"
          }</span>
        </div>
        <div class="kpi-card">
          <span class="kpi-label">First Token / Byte</span>
          <span class="kpi-value">${ttftVal !== null ? fmt(ttftVal, 2) + `<span class="kpi-unit">s</span>` : "-"}</span>
          <span class="kpi-sub">${
            t.ruler && t.ruler.top && t.ruler.top.c > 1 && t.ruler.top.ttft_max ? `c=${t.ruler.top.c}: ${fmt(t.ruler.top.ttft_min, 2)}-${fmt(t.ruler.top.ttft_max, 2)} s`
            : spMinT !== null && !(c1 && c1.ttft_min !== null) ? "min drafted TTFT (speculative)"
            : "cold / steady"
          }</span>
        </div>
        <div class="kpi-card">
          <span class="kpi-label">${t.speculative && t.speculative.speedup && !t.rounds_c1 ? "Speculative Speedup" : "Speculative Rounds"}</span>
          <span class="kpi-value" style="color:var(--c-draft)">${
            t.rounds_c1 ? fmt(t.rounds_c1.tokens_a_round, 2) + `<span class="kpi-unit">tok/rnd</span>`
            : t.speculative && t.speculative.speedup ? fmt(t.speculative.speedup, 2) + `<span class="kpi-unit">x</span>`
            : "-"
          }</span>
          <span class="kpi-sub">${
            t.rounds_c1 ? `${Math.round((t.rounds_c1.accept_rate || 0) * 100)}% accept &middot; ${fmt(t.rounds_c1.ms_a_round, 1)} ms/rnd`
            : t.speculative && t.speculative.speedup ? `${fmt(t.speculative.drafted_tps, 1)} vs ${fmt(t.speculative.plain_tps, 1)} tok/s${t.speculative.parity_total ? ` &middot; ${t.speculative.parity_passed}/${t.speculative.parity_total} exact` : ""}`
            : "no speculative data"
          }</span>
        </div>
        <div class="kpi-card">
          <span class="kpi-label">${t.composite_quality !== null ? "Composite Quality" : (logicTh || logicOff) ? "10-Q Logic Gate" : "Quality"}</span>
          <span class="kpi-value" style="color:var(--c-pass)">${
            t.composite_quality !== null ? fmt(t.composite_quality, 1) + `<span class="kpi-unit">%</span>`
            : logicTh ? `${logicTh.right}/${logicTh.n}<span class="kpi-unit">${fmt(logicTh.pct, 0)}%</span>`
            : logicOff ? `${logicOff.right}/${logicOff.n}<span class="kpi-unit">${fmt(logicOff.pct, 0)}%</span>`
            : "-"
          }</span>
          <span class="kpi-sub">${
            t.composite_n ? `across ${t.composite_n} core suites`
            : logicOff && logicTh ? `thinking off ${logicOff.right}/${logicOff.n} &rarr; on ${logicTh.right}/${logicTh.n}`
            : logicTh ? "thinking on (10-Q gate)"
            : logicOff ? "thinking off (10-Q gate)"
            : "no quality suite"
          }</span>
        </div>
        <div class="kpi-card">
          <span class="kpi-label">Weight Size &amp; Type</span>
          <span class="kpi-value">${t.weights && t.weights.weight_gib !== null && t.weights.weight_gib !== undefined ? esc(fmtGib(t.weights.weight_gib)) : (t.weights && t.weights.type_short ? esc(t.weights.type_short) : "-")}</span>
          <span class="kpi-sub">${esc((t.weights && t.weights.type) || "unmeasured")}${t.weights && t.weights.params ? ` &middot; ${esc(t.weights.params)}` : ""}</span>
        </div>
        <div class="kpi-card">
          <span class="kpi-label">Disk Storage Space</span>
          <span class="kpi-value">${t.weights && t.weights.disk_gib !== null && t.weights.disk_gib !== undefined ? esc(fmtGib(t.weights.disk_gib)) : "-"}</span>
          <span class="kpi-sub">${esc((t.weights && t.weights.note) || (t.weights && t.weights.disk_gib !== null && t.weights.disk_gib !== undefined ? "total checkpoint files on disk" : "no local storage footprint"))}</span>
        </div>
        <div class="kpi-card">
          <span class="kpi-label">Ledger History</span>
          <span class="kpi-value">${t.runs_count}<span class="kpi-unit">runs</span></span>
          <span class="kpi-sub">${esc(t.first_date)} to ${esc(t.last_date)}</span>
        </div>`}
      </section>

      ${t.trend && t.trend.length >= 2 ? `
        <section class="card">
          <div class="card-header">
            <div>
              <h3 class="card-title">Longitudinal Performance Trend</h3>
              <p class="card-sub">Every measured run in chronological order (${t.trend.length} data points). Hover any dot for run ID, plan, and engine commit.</p>
            </div>
          </div>
          <div class="chart-box" id="dossier-trend"></div>
        </section>
      ` : ""}

      ${t.ruler && t.ruler.scaling && t.ruler.scaling.length ? `
        <section class="card">
          <div class="card-header">
            <div>
              <h3 class="card-title">Latest Decode Ruler (${esc(t.ruler_name || "ruler")})</h3>
              <p class="card-sub">From run <code>${esc(t.ruler_run)}</code>. Aggregate tok/s (per-stream in parentheses) and TTFT range across concurrency levels.</p>
            </div>
          </div>
          <div class="grid-2" style="align-items:start">
            <div class="table-wrap">
              <table class="data-table">
                <thead>
                  <tr>
                    <th class="num">Streams</th>
                    <th class="num">Prose</th>
                    <th class="num">Code</th>
                    <th class="num">Structured</th>
                    <th class="num">List</th>
                    <th class="num">TTFT (s)</th>
                  </tr>
                </thead>
                <tbody>
                  ${t.ruler.scaling
                    .map((r) => {
                      const fmtCell = (p) => {
                        if (r[p] === undefined) return r.median_prompt && p === "prose" ? `${fmt(r.median_prompt, 1)} (med ${r.prompt_count})` : "-";
                        return r.c > 1 && r[p + "_ps"] ? `${fmt(r[p], 1)} <span style="color:var(--ink-muted)">(${fmt(r[p + "_ps"], 1)})</span>` : fmt(r[p], 1);
                      };
                      return `<tr>
                        <td class="num" style="font-weight:700">${r.c}</td>
                        <td class="num">${fmtCell("prose")}</td>
                        <td class="num" style="font-weight:600">${fmtCell("code")}</td>
                        <td class="num">${fmtCell("structured")}</td>
                        <td class="num">${fmtCell("list")}</td>
                        <td class="num">${r.ttft_min !== null ? `${fmt(r.ttft_min, 2)}-${fmt(r.ttft_max, 2)}` : "-"}</td>
                      </tr>`;
                    })
                    .join("")}
                </tbody>
              </table>
            </div>
            <div>
              ${t.ruler.scaling.length >= 2
                ? `<div class="chart-box" id="dossier-scaling"></div>`
                : `<div class="chart-box" id="dossier-c1-bars"></div>`}
            </div>
          </div>
        </section>
      ` : ""}

      ${(() => {
        const hasRounds = Boolean(t.rounds && Object.keys(t.rounds).length);
        const hasPrefill = Boolean((t.prefill_off && t.prefill_off.length) || (t.prefill_thinking && t.prefill_thinking.length));
        if (!hasRounds && !hasPrefill) return "";
        const roundsHtml = hasRounds ? `
          <section class="card">
            <div class="card-header">
              <div>
                <h3 class="card-title">Engine Speculative Rounds</h3>
                <p class="card-sub">Server-logged speculative drafting counters per concurrency level.</p>
              </div>
            </div>
            <div class="table-wrap">
              <table class="data-table">
                <thead>
                  <tr>
                    <th class="num">Streams</th>
                    <th class="num">Tok / Round</th>
                    <th class="num">Drafts / Round</th>
                    <th class="num">Accepted</th>
                    <th class="num">ms / Round</th>
                    <th class="num">Requests</th>
                  </tr>
                </thead>
                <tbody>
                  ${Object.entries(t.rounds)
                    .sort((a, b) => Number(a[0]) - Number(b[0]))
                    .map(([c, lv]) => `<tr>
                      <td class="num" style="font-weight:700">${esc(c)}</td>
                      <td class="num" style="color:var(--c-draft);font-weight:600">${fmt(lv.tokens_a_round, 2)}</td>
                      <td class="num">${fmt(lv.drafts_a_round, 2)}</td>
                      <td class="num">${lv.accept_rate !== null && lv.accept_rate !== undefined ? Math.round(lv.accept_rate * 100) + "%" : "-"}</td>
                      <td class="num">${fmt(lv.ms_a_round, 2)}</td>
                      <td class="num">${lv.requests ?? "-"}</td>
                    </tr>`)
                    .join("")}
                </tbody>
              </table>
            </div>
          </section>` : "";
        const prefillHtml = hasPrefill ? `
          <section class="card">
            <div class="card-header">
              <div>
                <h3 class="card-title">Cold Prefill Curve</h3>
                <p class="card-sub">Prompt ingestion tok/s vs prompt length (thinking off vs thinking on).</p>
              </div>
            </div>
            <div class="chart-box" id="dossier-prefill"></div>
          </section>` : "";
        return (hasRounds && hasPrefill) ? `<div class="grid-2">${roundsHtml}${prefillHtml}</div>` : `${roundsHtml}${prefillHtml}`;
      })()}

      ${suiteOffKeys.length ? `
        <section class="card">
          <div class="card-header">
            <div>
              <h3 class="card-title">Quality Suite Scorecards (Thinking Off)</h3>
              <p class="card-sub">Best / latest full-size evaluation recorded per benchmark across runs of this target.</p>
            </div>
          </div>
          ${renderScorecards(t.suite_off, suiteOffKeys)}
          ${suiteThinkKeys.length ? `
            <div style="margin-top:20px;padding-top:16px;border-top:1px solid var(--border)">
              <div class="kpi-label" style="margin-bottom:10px">Thinking-On Suite Scores</div>
              ${renderScorecards(t.suite_thinking, suiteThinkKeys)}
            </div>
          ` : ""}
        </section>
      ` : ""}

      ${t.logic && (t.logic.off || t.logic.thinking) ? (() => {
        const lo = t.logic.off;
        const lt = t.logic.thinking;
        const qids = Array.from(new Set([
          ...Object.keys((lo && lo.per_question) || {}),
          ...Object.keys((lt && lt.per_question) || {}),
        ]));
        return `<section class="card">
          <div class="card-header">
            <div>
              <h3 class="card-title">10-Question Logic Assessment (Thinking Off vs Thinking On)</h3>
              <p class="card-sub">Accuracy, token budget, and reasoning trace telemetry across all 10 logic dimensions.</p>
            </div>
            <div style="display:flex;gap:8px;flex-wrap:wrap;align-items:center">
              ${lo ? `<span class="pill ${lo.right === lo.n ? "pill-pass" : "pill-warn"}">Off: ${lo.right}/${lo.n} (${fmt(lo.pct, 1)}%)</span>` : ""}
              ${lt ? `<span class="pill ${lt.right === lt.n ? "pill-pass" : "pill-warn"}">Thinking: ${lt.right}/${lt.n} (${fmt(lt.pct, 1)}%)</span>` : ""}
              <button type="button" class="btn btn-sm copy-link-btn" data-copy-link="logic/${esc(t.target)}/">${LINK_SVG} Copy logic link</button>
              ${t.has_logic_transcripts ? `<a class="btn btn-sm btn-primary" href="#/logic/${encodeURIComponent(t.target)}">Before / After + Chain of Thought</a>` : ""}
            </div>
          </div>
          <div class="table-wrap" style="margin-bottom:${qids.length ? "14px" : "0"}">
            <table class="data-table">
              <thead>
                <tr>
                  <th>Mode</th>
                  <th class="num">Score</th>
                  <th class="num">Speed (tok/s)</th>
                  <th class="num">Budget (max_tokens)</th>
                  <th class="num">Avg Tokens</th>
                  <th class="num">Avg Thinking Chars</th>
                  <th class="num">Avg Latency</th>
                  <th class="num">Cut / Leaks</th>
                  <th class="num">Date</th>
                </tr>
              </thead>
              <tbody>
                ${[lo ? ["Thinking Off", lo] : null, lt ? ["Thinking On", lt] : null].filter(Boolean).map(([lbl, m]) => {
                  const tps = logicTps(m);
                  return `<tr>
                  <td style="font-weight:600">${esc(lbl)}</td>
                  <td class="num" style="font-weight:700">${m.right}/${m.n} (${fmt(m.pct, 1)}%)</td>
                  <td class="num" style="font-weight:600;color:var(--accent)">${tps !== null ? fmt(tps, 1) + " tok/s" : "-"}</td>
                  <td class="num">${m.max_tokens ? m.max_tokens.toLocaleString() : "-"}</td>
                  <td class="num">${m.avg_tokens !== undefined ? fmt(m.avg_tokens, 1) : "-"}</td>
                  <td class="num">${m.avg_reasoning_chars ? Math.round(m.avg_reasoning_chars).toLocaleString() : "-"}</td>
                  <td class="num">${m.avg_s !== undefined ? fmt(m.avg_s, 2) + " s" : "-"}</td>
                  <td class="num">${m.cut || 0} / ${m.leaks || 0}</td>
                  <td class="num" style="color:var(--ink-muted)">${esc(m.date || "")}</td>
                </tr>`;
                }).join("")}
              </tbody>
            </table>
          </div>
          ${qids.length ? `<div style="display:flex;flex-wrap:wrap;gap:6px">
            ${qids.map((qid) => {
              const po = lo && lo.per_question ? lo.per_question[qid] : null;
              const pt = lt && lt.per_question ? lt.per_question[qid] : null;
              const ok = pt !== null ? pt : po;
              const fixed = po === false && pt === true;
              const tag = (po !== null && pt !== null)
                ? `off:${po ? "ok" : "x"} / think:${pt ? "ok" : "x"}`
                : (ok ? "PASS" : "FAIL");
              return `<a class="pill pill-link ${fixed ? "pill-draft" : (ok ? "pill-pass" : "pill-fail")}" href="#/logic/${encodeURIComponent(t.target)}/${encodeURIComponent(qid)}" title="Open Before/After + Chain of Thought for ${esc(qid)}">${esc(qid)}: ${tag}</a>`;
            }).join("")}
          </div>` : ""}
        </section>`;
      })() : ""}

      ${t.speculative ? (() => {
        const sp = t.speculative;
        const bp = sp.by_phase || {};
        const phases = Object.keys(bp);
        const eng = sp.engine || null;
        return `<section class="card">
          <div class="card-header">
            <div>
              <h3 class="card-title">Speculative Decoding (Drafted vs Undrafted)</h3>
              <p class="card-sub">Streamed 256-token greedy decode throughput with drafting enabled vs <code>draft=false</code>, plus bit-for-bit greedy parity.</p>
            </div>
            <div style="display:flex;gap:8px;flex-wrap:wrap;align-items:center">
              ${sp.speedup ? `<span class="pill pill-draft">${fmt(sp.speedup, 2)}x speedup</span>` : ""}
              ${sp.drafted_tps ? `<span class="pill pill-info">${fmt(sp.drafted_tps, 1)} vs ${fmt(sp.plain_tps, 1)} tok/s</span>` : ""}
              ${sp.parity_total ? `<span class="pill ${sp.parity_passed === sp.parity_total ? "pill-pass" : "pill-fail"}">parity ${sp.parity_passed}/${sp.parity_total}</span>` : ""}
              ${eng && eng.tokens_a_round ? `<span class="pill pill-draft">${fmt(eng.tokens_a_round, 2)} tok/rnd${eng.accept_rate !== null && eng.accept_rate !== undefined ? " &middot; " + Math.round(eng.accept_rate * 100) + "% acc" : ""}</span>` : ""}
            </div>
          </div>
          ${phases.length ? `<div class="table-wrap">
            <table class="data-table">
              <thead>
                <tr>
                  <th>Domain</th>
                  <th class="num">Drafted (tok/s)</th>
                  <th class="num">Undrafted (tok/s)</th>
                  <th class="num">Speedup</th>
                  <th class="num">Drafted TTFT</th>
                  <th>Greedy Parity</th>
                  <th>SHA</th>
                </tr>
              </thead>
              <tbody>
                ${phases.map((ph) => {
                  const c = bp[ph] || {};
                  return `<tr>
                    <td class="mono" style="font-weight:600">${esc(ph)}</td>
                    <td class="num" style="font-weight:700;color:var(--accent)">${c.drafted_tps !== null && c.drafted_tps !== undefined ? fmt(c.drafted_tps, 1) : "-"}</td>
                    <td class="num">${c.plain_tps !== null && c.plain_tps !== undefined ? fmt(c.plain_tps, 1) : "-"}</td>
                    <td class="num" style="font-weight:600;color:var(--c-draft)">${c.speedup ? fmt(c.speedup, 2) + "x" : "-"}</td>
                    <td class="num">${c.drafted_ttft !== null && c.drafted_ttft !== undefined ? fmt(c.drafted_ttft, 2) + " s" : "-"}</td>
                    <td>${c.exact === true ? `<span class="pill pill-pass">EXACT</span>` : c.exact === false ? `<span class="pill pill-fail">DIFF</span>` : `<span class="pill">n/a</span>`}</td>
                    <td class="mono" style="font-size:11.5px;color:var(--ink-muted)">${esc(c.drafted_sha || "")}</td>
                  </tr>`;
                }).join("")}
              </tbody>
            </table>
          </div>` : ""}
        </section>`;
      })() : ""}

      ${t.vision ? (() => {
        const v = t.vision;
        const cases = v.cases || [];
        return `<section class="card">
          <div class="card-header">
            <div>
              <h3 class="card-title">Built-in Offline Vision Check</h3>
              <p class="card-sub">6 synthetic PNG multimodal tests (color/shape, verbatim OCR, counting, left-vs-right spatial layout, 2-image OCR arithmetic, and bar chart height).</p>
            </div>
            <div style="display:flex;gap:8px;flex-wrap:wrap;align-items:center">
              ${v.skipped
                ? `<span class="pill">Skipped: ${esc(v.reason || "text-only")}</span>`
                : `<span class="pill ${v.right === v.n ? "pill-pass" : "pill-fail"}">${v.right}/${v.n} (${fmt(v.pct, 1)}%)</span>
                   ${v.avg_tps ? `<span class="pill pill-info">${fmt(v.avg_tps, 1)} tok/s</span>` : ""}`}
            </div>
          </div>
          ${cases.length ? `<div style="display:flex;flex-wrap:wrap;gap:6px">
            ${cases.map((c) => `<span class="pill ${c.ok ? "pill-pass" : "pill-fail"}" title="got ${esc(c.got)} (want ${esc(c.want)}), ${c.tps ? fmt(c.tps, 1) + " tok/s, " : ""}${fmt(c.s, 2)}s">${esc(c.id)}: ${c.ok ? "PASS" : "FAIL"} (${esc(c.got)})</span>`).join("")}
          </div>` : ""}
        </section>`;
      })() : ""}

      ${renderVideoGalleryCard(t)}
      ${renderImageGalleryCard(t)}
      ${renderGameDemoCard(t)}
      ${renderGpuDemoCard(t)}
      ${renderVoxelCard(t)}

      ${checkEntries.length ? `
        <section class="card">
          <div class="card-header">
            <div>
              <h3 class="card-title">Latest Verification Checks</h3>
              <p class="card-sub">Most recent status for every functional, grammar, tool, sampling, speech, OCR, or agentic check.</p>
            </div>
          </div>
          <div class="check-list">
            ${checkEntries
              .map(([ck, cv]) => {
                const cls = cv.ok === true ? "pill-pass" : cv.ok === false ? "pill-fail" : "pill-info";
                const lbl = cv.ok === true ? "PASS" : cv.ok === false ? "FAIL" : "MEASURED";
                return `<div class="check-item">
                  <span class="check-name">${esc(ck)}</span>
                  <span><span class="pill ${cls}">${lbl}</span></span>
                  <span class="check-summary">${esc(cv.summary)}</span>
                </div>`;
              })
              .join("")}
          </div>
        </section>
      ` : ""}

      <section class="card">
        <div class="card-header">
          <div>
            <h3 class="card-title">Complete Run Ledger (${runs.length} ${runs.length === 1 ? "Run" : "Runs"}, Newest First)</h3>
            <p class="card-sub">Expand any run to inspect its exact identity commits, rulers, suite scores, and raw check summaries.</p>
          </div>
        </div>
        <div id="dossier-runs">
          ${runs
            .map((r, idx) => {
              const stCls = r.status === "done" || r.status === "published" ? "pill-pass" : (r.status || "").startsWith("abort") ? "pill-fail" : "pill-warn";
              const rNames = Object.keys(r.rulers || {});
              const sNames = Object.keys(r.suite || {});
              const lNames = Object.keys(r.logic || {});
              const cks = Object.entries(r.checks || {});
              const isTargetRun = Boolean(targetRunId && r.run === targetRunId);
              const runLink = `target/${t.target}/${r.run}/`;
              const identHtml = Object.entries(r.identity || {})
                .map(([k, v]) => `<span class="pill"><strong>${esc(k)}</strong>: ${esc(String(v).slice(0, 70))}</span>`)
                .join("");

              return `<details class="run-item ${isTargetRun ? "run-targeted" : ""}" data-run-id="${esc(r.run)}" ${(isTargetRun || (!targetRunId && idx === 0)) ? "open" : ""}>
                <summary>
                  <div style="display:flex;align-items:center;gap:10px;flex-wrap:wrap">
                    <span class="mono" style="font-weight:700">${esc(r.started || r.run)}</span>
                    <span class="mono" style="color:var(--ink-muted)">${esc(r.run)}</span>
                    <span class="pill">${esc(r.plan || "run")}</span>
                    <span class="pill ${stCls}">${esc(r.status || "?")}</span>
                  </div>
                  <div style="display:flex;gap:6px;flex-wrap:wrap;align-items:center">
                    ${rNames.length ? `<span class="pill">${rNames.length} ${rNames.length === 1 ? "ruler" : "rulers"}</span>` : ""}
                    ${sNames.length ? `<span class="pill">${sNames.length} ${sNames.length === 1 ? "suite" : "suites"}</span>` : ""}
                    <span class="pill">${cks.length} ${cks.length === 1 ? "check" : "checks"}</span>
                    <button type="button" class="icon-copy-btn" data-copy-link="${esc(runLink)}" title="Copy external link to this run">${LINK_SVG} Link</button>
                  </div>
                </summary>
                <div class="run-body">
                  ${identHtml ? `<div style="display:flex;flex-wrap:wrap;gap:6px">${identHtml}</div>` : ""}
                  ${lNames.length ? `
                    <div style="display:flex;flex-wrap:wrap;gap:8px;align-items:center">
                      ${lNames.map((ln) => {
                        const lm = r.logic[ln] || {};
                        return `<span class="pill ${lm.right === lm.n ? "pill-pass" : "pill-warn"}">${esc(lm.mode || ln)}: <strong>${lm.right}/${lm.n}</strong> (${fmt(lm.pct, 0)}%)</span>`;
                      }).join("")}
                      ${t.has_logic_transcripts ? `<a class="btn btn-sm" href="#/logic/${encodeURIComponent(t.target)}">Inspect Before / After + CoT</a>` : ""}
                    </div>
                  ` : ""}
                  ${renderRunVideoStrip(t, r)}
                  ${renderRunImageStrip(t, r)}
                  ${Array.isArray(r.gpu_demos) && r.gpu_demos.length ? `
                    <div style="display:flex;flex-wrap:wrap;gap:8px;align-items:center">
                      ${r.gpu_demos.map((dm) => {
                        const isG = isGameEntry(dm);
                        const ev = evalDemoEntry(t, dm);
                        const playUrl = ev.bestMode && ev.bestMode.html_file ? assetUrl(ev.bestMode.html_file) : (dm.html_file ? assetUrl(dm.html_file) : "");
                        const lbl = `${dm.scene_title || dm.scene_id}: ${ev.verdictLabel}`;
                        return `<span class="pill ${ev.verdictClass}">${esc(lbl)}</span>` + (playUrl ? `<a class="btn btn-primary btn-xs" href="${esc(playUrl)}" target="_blank" rel="noopener">&#9654; ${isG ? "Play Live Game" : "Launch Demo"}</a>` : "");
                      }).join("")}
                    </div>
                  ` : ""}
                  ${rNames
                    .map((rn) => {
                      const cells = r.rulers[rn] || [];
                      return `<div>
                        <div class="kpi-label" style="margin-bottom:6px">${esc(rn)}</div>
                        <div class="mono" style="font-size:11.5px;color:var(--ink-2);line-height:1.6">
                          ${cells.map((x) => `c=${x.c} ${esc(x.phase)}: <strong>${fmt(x.agg, 1)}</strong> (${fmt(x.per_stream, 1)}/s, ttft ${x.ttft ?? "-"}s)`).join(" &middot; ")}
                        </div>
                      </div>`;
                    })
                    .join("")}
                  ${sNames
                    .map((sn) => {
                      const sc = r.suite[sn] || {};
                      return `<div>
                        <div class="kpi-label" style="margin-bottom:6px">${esc(sn)}</div>
                        <div style="display:flex;flex-wrap:wrap;gap:6px">
                          ${Object.entries(sc).map(([k, v]) => `<span class="pill">${esc(k)}: <strong>${v.passed}/${v.cases}</strong></span>`).join("")}
                        </div>
                      </div>`;
                    })
                    .join("")}
                  ${cks.length ? `
                    <div class="check-list">
                      ${cks
                        .map(([k, v]) => {
                          const cls = v.ok === true ? "pill-pass" : v.ok === false ? "pill-fail" : "pill-info";
                          const lbl = v.ok === true ? "PASS" : v.ok === false ? "FAIL" : "MEASURED";
                          const isTargetCk = Boolean(isTargetRun && targetCheck === k);
                          const ckLink = `${runLink}?check=${encodeURIComponent(k)}`;
                          return `<div class="check-item ${isTargetCk ? "check-targeted" : ""}" data-check-name="${esc(k)}">
                            <span class="check-name" style="display:inline-flex;align-items:center;gap:6px">
                              ${esc(k)}
                              <button type="button" class="icon-copy-btn" style="padding:1px 5px;font-size:10px" data-copy-link="${esc(ckLink)}" title="Copy direct link to ${esc(k)} in ${esc(r.run)}">#</button>
                            </span>
                            <span><span class="pill ${cls}">${lbl}</span></span>
                            <span class="check-summary">${esc(v.summary || "")}</span>
                          </div>`;
                        })
                        .join("")}
                    </div>
                  ` : ""}
                </div>
              </details>`;
            })
            .join("")}
        </div>
      </section>
    </div>`;

    // Bind Compare toggle button
    const cmpBtn = document.getElementById("dossier-cmp-btn");
    cmpBtn.addEventListener("click", () => {
      toggleCompare(targetId);
      const nowIn = state.compareIds.includes(targetId);
      cmpBtn.textContent = nowIn ? "In Comparator" : "+ Add to Comparator";
      cmpBtn.classList.toggle("btn-primary", nowIn);
    });

    // Draw dossier charts
    if (t.trend && t.trend.length >= 2) {
      C.targetTrend(document.getElementById("dossier-trend"), t.trend, { color: C.hwColor(t.hw_key) });
    }
    if (t.ruler && t.ruler.scaling) {
      if (t.ruler.scaling.length >= 2) {
        const series = ["code", "prose", "structured", "list"]
          .map((p, idx) => ({
            label: p,
            color: C.SERIES_PALETTE[idx],
            points: t.ruler.scaling.filter((r) => r[p] !== undefined).map((r) => ({ c: r.c, y: r[p] })),
          }))
          .filter((s) => s.points.length);
        C.scalingCurves(document.getElementById("dossier-scaling"), series, { yLabel: "Aggregate tok/s", unit: "tok/s", dec: 0 });
      } else if (c1) {
        const barRows = ["prose", "code", "structured", "list"]
          .filter((p) => c1[p] !== undefined)
          .map((p, idx) => ({
            label: p,
            value: c1[p],
            valueText: `${fmt(c1[p], 1)} tok/s`,
            color: C.SERIES_PALETTE[idx],
          }));
        C.horizontalBars(document.getElementById("dossier-c1-bars"), barRows, { labelW: 95, rightW: 110, rowH: 34, width: 520 });
      }
    }
    if ((t.prefill_off && t.prefill_off.length) || (t.prefill_thinking && t.prefill_thinking.length)) {
      const pfSeries = [];
      if (t.prefill_off && t.prefill_off.length) pfSeries.push({ label: "Thinking Off", color: "var(--c-m5)", points: t.prefill_off });
      if (t.prefill_thinking && t.prefill_thinking.length) pfSeries.push({ label: "Thinking On", color: "var(--c-draft)", points: t.prefill_thinking });
      C.prefillCurves(document.getElementById("dossier-prefill"), pfSeries, {});
    }

    bindCopyButtons(app);
    bindImageGallery(app);
    if (targetRunId) {
      const runEl = Array.from(app.querySelectorAll("[data-run-id]")).find((el) => el.dataset.runId === targetRunId);
      if (runEl) {
        const ckEl = targetCheck
          ? Array.from(runEl.querySelectorAll("[data-check-name]")).find((el) => el.dataset.checkName === targetCheck)
          : null;
        scrollToEl(ckEl || runEl);
      }
    }
  }

  /* VIEW 8: METHODOLOGY & FIELD NOTES */

  function linkifyProse(text) {
    return esc(text)
      .replace(/`([^`]+)`/g, "<code>$1</code>")
      .replace(/(github\.com\/([A-Za-z0-9_.-]+)\/([A-Za-z0-9_.-]+))/g, (full, _m, ow, repo) => {
        if (ow.toLowerCase() === "bobclawblaw" && state.recipesBySlug && state.recipesBySlug[repo.toLowerCase()]) {
          return `<a href="#/recipe/${encodeURIComponent(state.recipesBySlug[repo.toLowerCase()].slug)}">${full}</a>`;
        }
        return `<a href="https://${full}" target="_blank" rel="noopener">${full}</a>`;
      });
  }

  function renderNotes(app) {
    const d = state.data;
    const sections = d.notes_sections || [];
    const statsMdHref = mirrorEnabled() ? assetUrl("raw/recipe-harness/STATS.md") : "https://github.com/cantkow/recipe-harness/blob/main/STATS.md";
    const statsPdfHref = mirrorEnabled() ? assetUrl("raw/recipe-harness/STATS.pdf") : "https://github.com/cantkow/recipe-harness/blob/main/STATS.pdf";

    app.innerHTML = `<div class="view-enter">
      <div class="section-head" style="margin-top:0">
        <div>
          <h2>Methodology, Grader Notes &amp; Off-Harness Records</h2>
          <p>How <code>recipe-harness</code> measures models reproducibly, plus every note maintained in <code>stats/notes.md</code>.</p>
        </div>
        <div style="display:flex;gap:8px">
          <a class="btn btn-sm" href="${statsMdHref}" target="_blank" rel="noopener">STATS.md</a>
          <a class="btn btn-sm" href="${statsPdfHref}" target="_blank" rel="noopener">STATS.pdf</a>
          <a class="btn btn-sm" href="${esc(assetUrl("data/summary.json"))}" download="recipe-harness-summary.json">Download JSON</a>
        </div>
      </div>

      <section class="card notes-prose">
        <div class="card-header"><h3 class="card-title">How Measurements Are Collected</h3></div>
        <p>
          By default, <code>python3 -m harness run &lt;target&gt;</code> (and <code>python3 -m harness logic &lt;target-or-url&gt;</code>)
          runs the fast <strong>10-question logic gate</strong> in both Thinking-Off (up to 16,384 tokens) and Thinking-On (up to 50,176 tokens,
          auto-capped to the server window) modes as the initial quality screen, logging full Chain-of-Thought traces locally and archiving
          side-by-side diffs under <code>stats/logic/</code>. Deeper throughput, serving, soak, and full multi-hour quality suites
          (<code>--plan quick</code>, <code>quick-soak</code>, <code>quality-off</code>, <code>thinking</code>, <code>full</code>) are
          opt-in plans that lock the machine, restart the recipe cleanly, and verify serving identity before recording results.
        </p>
        <div class="grid-3" style="margin-top:14px">
          <div class="scorecard">
            <div class="scorecard-name" style="margin-bottom:6px">Default Gate: 10-Question Logic</div>
            <div style="font-size:12.5px;color:var(--ink-2)">10 mathematically verified, anti-memorization logic puzzles run greedy with thinking off and on (1-2 min). Every endpoint and question has a permanent external link (<code>/logic/&lt;target&gt;/&lt;question&gt;/</code>).</div>
          </div>
          <div class="scorecard">
            <div class="scorecard-name" style="margin-bottom:6px">Optional Rulers &amp; Extended Suites</div>
            <div style="font-size:12.5px;color:var(--ink-2)">Decode rulers across 1 to 16+ streams with server-side speculative round counters, plus optional GSM8K, HumanEval, IFEval, MMLU, MATH-500, Tools, JSON, Vision, Soak, and Draft Determinism suites.</div>
          </div>
          <div class="scorecard">
            <div class="scorecard-name" style="margin-bottom:6px">OCR, Speech &amp; Agentic Checks</div>
            <div style="font-size:12.5px;color:var(--ink-2)">OCR checks text and box drift; Speech tests real-time factor, WER, cloning, steering, LACI, and /v1/audio/edit; Agentic runs multi-turn tool trails up to 262k context. Every run has its own direct link (<code>/target/&lt;target&gt;/&lt;run&gt;/</code>).</div>
          </div>
        </div>
      </section>

      ${sections
        .map((sec) => `<section class="card notes-prose">
          <div class="card-header"><h3 class="card-title">${esc(sec.title)}</h3></div>
          ${sec.blocks
            .map((b) => {
              if (b.type === "text") return `<p>${linkifyProse(b.text)}</p>`;
              if (b.type === "table") {
                return `<div class="table-wrap" style="margin:12px 0">
                  <table class="data-table">
                    <thead><tr>${b.headers.map((h) => `<th>${esc(h)}</th>`).join("")}</tr></thead>
                    <tbody>
                      ${b.rows.map((r) => `<tr>${r.map((cell) => `<td>${linkifyProse(cell)}</td>`).join("")}</tr>`).join("")}
                    </tbody>
                  </table>
                </div>`;
              }
              return "";
            })
            .join("")}
        </section>`)
        .join("")}
    </div>`;
  }

  /* VIEW: 10-QUESTION LOGIC ASSESSMENT */

  async function fetchLogicTranscript(tid) {
    if (!tid) return null;
    if (state.logicTranscriptCache[tid] !== undefined) return state.logicTranscriptCache[tid];
    try {
      const resp = await fetch(assetUrl(`data/logic/${encodeURIComponent(tid)}.json`));
      if (!resp.ok) {
        state.logicTranscriptCache[tid] = null;
        return null;
      }
      const data = await resp.json();
      state.logicTranscriptCache[tid] = data;
      return data;
    } catch (e) {
      state.logicTranscriptCache[tid] = null;
      return null;
    }
  }

  async function renderLogic(app, rest, params, opts) {
    const d = state.data;
    const qs = d.logic_questions || [];
    const segs = Array.isArray(rest) ? rest : [];
    const fromRoute = Boolean(opts && opts.fromRoute);
    const evaluated = d.targets
      .filter((t) => t.logic && (t.logic.off || t.logic.thinking))
      .sort((a, b) => {
        const ad = a.last_started || a.last_date || "";
        const bd = b.last_started || b.last_date || "";
        return bd.localeCompare(ad) || a.target.localeCompare(b.target);
      });

    // Collect all "+thinking fixed" highlights across all evaluated targets
    const fixedCases = [];
    evaluated.forEach((t) => {
      const lo = t.logic.off;
      const lt = t.logic.thinking;
      if (!lo || !lt) return;
      qs.forEach((q) => {
        const ro = ((lo.questions) || []).find((x) => x.id === q.id);
        const rt = ((lt.questions) || []).find((x) => x.id === q.id);
        const po = ro ? ro.ok : (lo.per_question ? lo.per_question[q.id] : null);
        const pt = rt ? rt.ok : (lt.per_question ? lt.per_question[q.id] : null);
        if (po === false && pt === true) {
          fixedCases.push({
            target: t.target,
            shortModel: t.model_name.split(",")[0].split("(")[0].trim(),
            qid: q.id,
            gotOff: ro ? ro.got : "x",
            gotThink: rt ? rt.got : q.answer,
          });
        }
      });
    });

    // Resolve deep-linked target and/or question from clean path (#/logic/<t>/<q>, #/logic/q/<q>) or query params
    let routeTarget = (params && params.get("target")) || null;
    let routeQ = (params && params.get("q")) || null;
    let deepLinkedQuestionOnly = false;
    if (segs.length >= 2 && segs[0] === "q") {
      routeQ = segs[1];
      deepLinkedQuestionOnly = true;
    } else if (segs.length >= 1) {
      if (evaluated.some((t) => t.target === segs[0])) {
        routeTarget = segs[0];
        if (segs.length >= 2 && qs.some((q) => q.id === segs[1])) routeQ = segs[1];
      } else if (qs.some((q) => q.id === segs[0])) {
        routeQ = segs[0];
        deepLinkedQuestionOnly = true;
      }
    }

    const wasDeepLinked = Boolean(fromRoute && (routeTarget || routeQ));
    if (routeTarget && evaluated.some((t) => t.target === routeTarget)) {
      state.logicSelected = routeTarget;
      if (!routeQ) {
        const matchFix = fixedCases.find((f) => f.target === routeTarget);
        if (matchFix) state.logicQuestionId = matchFix.qid;
      }
    }
    if (routeQ && qs.some((q) => q.id === routeQ)) {
      state.logicQuestionId = routeQ;
    }
    if (!state.logicSelected || !evaluated.some((t) => t.target === state.logicSelected)) {
      state.logicSelected = fixedCases.length ? fixedCases[0].target : (evaluated.length ? evaluated[0].target : null);
    }
    if (!state.logicQuestionId || !qs.some((q) => q.id === state.logicQuestionId)) {
      const matchFix = fixedCases.find((f) => f.target === state.logicSelected);
      state.logicQuestionId = matchFix ? matchFix.qid : (qs.length ? qs[0].id : null);
    }

    const offPcts = evaluated.map((t) => t.logic.off && t.logic.off.pct).filter((v) => v !== null && v !== undefined);
    const thPcts = evaluated.map((t) => t.logic.thinking && t.logic.thinking.pct).filter((v) => v !== null && v !== undefined);
    const avgOff = offPcts.length ? offPcts.reduce((a, b) => a + b, 0) / offPcts.length : null;
    const avgTh = thPcts.length ? thPcts.reduce((a, b) => a + b, 0) / thPcts.length : null;
    const lift = avgOff !== null && avgTh !== null ? avgTh - avgOff : null;
    const activeTarget = evaluated.find((t) => t.target === state.logicSelected) || null;
    const activeTranscript = activeTarget && activeTarget.has_logic_transcripts ? await fetchLogicTranscript(activeTarget.target) : null;

    app.innerHTML = `<div class="view-enter">
      <div class="section-head" style="margin-top:0">
        <div>
          <h2>10-Question Logic &amp; Reasoning Assessment</h2>
          <p>Default initial quality gate across 10 orthogonal logic dimensions, run in both Thinking-Off (up to 16,384-token budget) and Thinking-On (up to 50,176-token budget) modes with full thinking traces and direct shareable test links.</p>
        </div>
        <div style="display:flex;gap:8px;flex-wrap:wrap;align-items:center">
          <span class="pill pill-info"><code>python3 -m harness run &lt;target&gt;</code></span>
          <button type="button" class="btn btn-sm copy-link-btn" data-copy-link="logic/">${LINK_SVG} Copy page link</button>
        </div>
      </div>

      <section class="kpi-grid" style="grid-template-columns:repeat(4,minmax(0,1fr))">
        <div class="kpi-card">
          <span class="kpi-label">Evaluated Endpoints</span>
          <span class="kpi-value">${evaluated.length}<span class="kpi-unit">${evaluated.length === 1 ? "target" : "targets"}</span></span>
          <span class="kpi-sub">10 orthogonal logic questions per mode</span>
        </div>
        <div class="kpi-card">
          <span class="kpi-label">Avg Thinking Off</span>
          <span class="kpi-value" style="color:var(--c-spark)">${avgOff !== null ? fmt(avgOff, 1) + `<span class="kpi-unit">%</span>` : "-"}</span>
          <span class="kpi-sub">Greedy baseline (max_tokens up to 16,384)</span>
        </div>
        <div class="kpi-card">
          <span class="kpi-label">Avg Thinking On</span>
          <span class="kpi-value" style="color:var(--c-pass)">${avgTh !== null ? fmt(avgTh, 1) + `<span class="kpi-unit">%</span>` : "-"}</span>
          <span class="kpi-sub">Full reasoning (max_tokens up to 50,176)</span>
        </div>
        <div class="kpi-card">
          <span class="kpi-label">Thinking Accuracy Lift</span>
          <span class="kpi-value" style="color:var(--c-draft)">${lift !== null ? `${lift >= 0 ? "+" : ""}${fmt(lift, 1)}<span class="kpi-unit">pts</span>` : "-"}</span>
          <span class="kpi-sub">Measured gain from enabling thinking mode</span>
        </div>
      </section>

      <section class="card">
        <div class="card-header">
          <div>
            <h3 class="card-title">Evaluated Endpoints: Thinking Off vs Thinking On</h3>
            <p class="card-sub">Click any row to inspect its per-question reasoning breakdown below, or open its full target dossier.</p>
          </div>
        </div>
        ${evaluated.length ? `
          <div class="table-wrap">
            <table class="data-table">
              <thead>
                <tr>
                  <th>Model &amp; Target</th>
                  <th>Hardware</th>
                  <th class="num">Thinking Off</th>
                  <th class="num">Thinking On</th>
                  <th class="num">Lift</th>
                  <th>Gate: Struct / Tools / Vis / Spec</th>
                  <th class="num">Measured</th>
                  <th class="num">Share</th>
                </tr>
              </thead>
              <tbody>
                ${evaluated.map((t) => {
                  const lo = t.logic.off;
                  const lt = t.logic.thinking;
                  const oTps = logicTps(lo);
                  const tTps = logicTps(lt);
                  const diff = lo && lt ? lt.pct - lo.pct : null;
                  const isSel = activeTarget && activeTarget.target === t.target;
                  const ck = t.latest_checks || {};
                  const capPill = (label, rec) => {
                    if (!rec) return `<span class="pill" style="opacity:0.45">${label}: -</span>`;
                    if (rec.ok === true) return `<span class="pill pill-pass" title="${esc(rec.summary || "")}">${label}: PASS</span>`;
                    if (rec.ok === false) return `<span class="pill pill-fail" title="${esc(rec.summary || "")}">${label}: FAIL</span>`;
                    return `<span class="pill" title="${esc(rec.summary || "")}">${label}: skip</span>`;
                  };
                  const visPill = () => {
                    if (t.vision) {
                      if (t.vision.skipped) return `<span class="pill" title="${esc(t.vision.reason || "")}">vis: text-only</span>`;
                      return `<span class="pill ${t.vision.right === t.vision.n ? "pill-pass" : "pill-fail"}">vis: ${t.vision.right}/${t.vision.n}</span>`;
                    }
                    if (t.suite_off && t.suite_off.vision && t.suite_off.vision.cases > 0) {
                      const sv = t.suite_off.vision;
                      return `<span class="pill ${sv.passed === sv.cases ? "pill-pass" : "pill-warn"}">vis: ${sv.passed}/${sv.cases}</span>`;
                    }
                    return capPill("vis", ck.vision);
                  };
                  const specPill = () => {
                    if (t.speculative && t.speculative.speedup) {
                      const sp = t.speculative;
                      const ok = !sp.parity_total || sp.parity_passed === sp.parity_total;
                      return `<span class="pill ${ok ? "pill-draft" : "pill-fail"}" title="Drafted ${fmt(sp.drafted_tps, 1)} vs plain ${fmt(sp.plain_tps, 1)} tok/s, parity ${sp.parity_passed}/${sp.parity_total}">spec: ${fmt(sp.speedup, 2)}x</span>`;
                    }
                    if (t.rounds_c1 && t.rounds_c1.tokens_a_round) {
                      return `<span class="pill pill-draft" title="Engine rounds from ruler">${fmt(t.rounds_c1.tokens_a_round, 2)}/rnd</span>`;
                    }
                    return `<span class="pill" style="opacity:0.45">spec: -</span>`;
                  };
                  return `<tr class="row-clickable" data-logic-sel="${esc(t.target)}" style="${isSel ? "background:var(--accent-soft)" : ""}">
                    <td style="max-width:290px">
                      <div class="model-cell">
                        <span class="model-cell-title" style="white-space:normal">${esc(t.model_name)}</span>
                        <span class="model-cell-id"><a href="#/target/${encodeURIComponent(t.target)}" onclick="event.stopPropagation()">${esc(t.target)}</a> ${recipePill(t.recipe_url, t.recipe_repo, "recipe")}</span>
                      </div>
                    </td>
                    <td>${hwBadge(t)}</td>
                    <td class="num">
                      ${lo ? `<div><span class="pill ${lo.right === lo.n ? "pill-pass" : "pill-warn"}">${lo.right}/${lo.n} (${fmt(lo.pct, 0)}%)</span></div>
                      <div style="font-size:11px;color:var(--ink-2);margin-top:3px"><strong>${oTps !== null ? fmt(oTps, 1) + " tok/s" : "-"}</strong> &middot; ${Math.round(lo.avg_tokens || 0)} tok</div>` : "-"}
                    </td>
                    <td class="num">
                      ${lt ? `<div><span class="pill ${lt.right === lt.n ? "pill-pass" : "pill-warn"}">${lt.right}/${lt.n} (${fmt(lt.pct, 0)}%)</span></div>
                      <div style="font-size:11px;color:var(--ink-2);margin-top:3px"><strong>${tTps !== null ? fmt(tTps, 1) + " tok/s" : "-"}</strong> &middot; ${Math.round(lt.avg_reasoning_chars || 0).toLocaleString()}c</div>` : "-"}
                    </td>
                    <td class="num">${diff !== null ? `<span class="${diff > 0 ? "delta-pos" : diff < 0 ? "delta-neg" : "delta-neu"}">${diff > 0 ? "+" : ""}${fmt(diff, 0)} pts</span>` : "-"}</td>
                    <td><div style="display:flex;gap:4px;flex-wrap:wrap">${capPill("struct", ck.structured)}${capPill("tools", ck.tools)}${visPill()}${specPill()}</div></td>
                    <td class="num" style="color:var(--ink-muted)">${esc((lt && lt.date) || (lo && lo.date) || t.last_date)}</td>
                    <td class="num"><button type="button" class="icon-copy-btn" data-copy-link="logic/${esc(t.target)}/" title="Copy direct link to ${esc(t.target)} logic results">${LINK_SVG} Link</button></td>
                  </tr>`;
                }).join("")}
              </tbody>
            </table>
          </div>
        ` : `<p class="card-sub">No endpoints have recorded logic assessment runs yet. Run <code>python3 -m harness logic &lt;target&gt;</code> to add results.</p>`}
      </section>

      ${evaluated.length >= 2 ? `
        <section class="card">
          <div class="card-header">
            <div>
              <h3 class="card-title">Cross-Endpoint Per-Question Matrix (Off / Thinking)</h3>
              <p class="card-sub">Every question across all ${evaluated.length} evaluated endpoints. Click any badge to inspect the full Before / After answers and Chain of Thought below.</p>
            </div>
          </div>
          <div class="table-wrap">
            <table class="data-table">
              <thead>
                <tr>
                  <th class="num">#</th>
                  <th>Question</th>
                  <th class="num">Want</th>
                  ${evaluated.map((t) => `<th style="text-align:center"><a href="#/target/${encodeURIComponent(t.target)}">${esc(t.model_name.split(",")[0].split("(")[0].trim())}</a><div class="mono" style="font-size:10px;color:var(--ink-muted);text-transform:none;font-weight:400">${esc(t.hw_short)}</div></th>`).join("")}
                </tr>
              </thead>
              <tbody>
                ${qs.map((q, idx) => `<tr>
                  <td class="num">${idx + 1}</td>
                  <td>
                    <div class="mono" style="font-weight:600">${esc(q.id)}</div>
                    <div style="font-size:11px;color:var(--ink-muted)">${esc(q.category)}</div>
                  </td>
                  <td class="num" style="font-weight:700">${esc(q.answer)}</td>
                  ${evaluated.map((t) => {
                    const lo = t.logic.off;
                    const lt = t.logic.thinking;
                    const ro = ((lo && lo.questions) || []).find((x) => x.id === q.id);
                    const rt = ((lt && lt.questions) || []).find((x) => x.id === q.id);
                    const po = ro ? ro.ok : (lo && lo.per_question ? lo.per_question[q.id] : null);
                    const pt = rt ? rt.ok : (lt && lt.per_question ? lt.per_question[q.id] : null);
                    const wrapBtn = (pillHtml) => `<td style="text-align:center"><button type="button" class="cot-cell-btn" data-inspect-t="${esc(t.target)}" data-inspect-q="${esc(q.id)}">${pillHtml}</button></td>`;
                    if (po === false && pt === true) {
                      return wrapBtn(`<span class="pill pill-draft" title="Click to view Before/After + Chain of Thought: Off got ${esc(ro ? ro.got : "wrong")}, Thinking fixed to ${esc(rt ? rt.got : q.answer)}">${esc(ro ? ro.got : "x")} &rarr; ${esc(rt ? rt.got : q.answer)}</span>`);
                    }
                    if (po === true && pt === true) {
                      return wrapBtn(`<span class="pill pill-pass" title="Click to view Before/After + Chain of Thought (${rt ? rt.reasoning_chars.toLocaleString() + "c think" : ""})">PASS / PASS</span>`);
                    }
                    if (po === true && pt === false) {
                      return wrapBtn(`<span class="pill pill-fail">PASS &rarr; FAIL</span>`);
                    }
                    if (po === false && pt === false) {
                      return wrapBtn(`<span class="pill pill-fail">FAIL / FAIL</span>`);
                    }
                    return `<td style="text-align:center"><span class="delta-neu">-</span></td>`;
                  }).join("")}
                </tr>`).join("")}
              </tbody>
            </table>
          </div>
        </section>
      ` : ""}

      ${activeTarget ? (() => {
        const curQ = qs.find((q) => q.id === state.logicQuestionId) || qs[0];
        const qIdx = qs.findIndex((q) => q.id === curQ.id);
        const offT = activeTranscript && activeTranscript.off && activeTranscript.off.questions ? activeTranscript.off.questions[curQ.id] : null;
        const thT = activeTranscript && activeTranscript.thinking && activeTranscript.thinking.questions ? activeTranscript.thinking.questions[curQ.id] : null;
        const wasFixed = offT && thT && !offT.ok && thT.ok;
        const offPaneCls = offT ? (offT.ok ? "cot-pass" : "cot-fail") : "";
        const thPaneCls = thT ? (wasFixed ? "cot-fixed" : (thT.ok ? "cot-pass" : "cot-fail")) : "";

        const testRelLink = `logic/${activeTarget.target}/${curQ.id}/`;
        const testFullUrl = permalinkUrl(testRelLink);

        return `<section class="card ${wasDeepLinked ? "card-targeted" : ""}" id="logic-cot-inspector">
          <div class="card-header">
            <div>
              <div style="display:flex;gap:8px;flex-wrap:wrap;margin-bottom:4px">
                <span class="pill pill-draft">Before / After + Chain of Thought</span>
                ${hwBadge(activeTarget)}
                ${wasFixed ? `<span class="pill pill-draft">+thinking fixed (${esc(offT.got)} &rarr; ${esc(thT.got)})</span>` : ""}
              </div>
              <h3 class="card-title">Side-by-Side Answer &amp; Chain-of-Thought Inspector</h3>
              <p class="card-sub">Compare the exact Thinking-Off reply on the left against the full Thinking-On Chain of Thought (<code>reasoning_content</code>) and final answer on the right.</p>
            </div>
            <div style="display:flex;gap:8px;flex-wrap:wrap;align-items:center">
              <select class="select" id="cot-target-sel" aria-label="Select endpoint">
                ${evaluated.map((t) => `<option value="${esc(t.target)}" ${t.target === activeTarget.target ? "selected" : ""}>${esc(t.model_name.split(",")[0].trim())} (${esc(t.hw_short)})</option>`).join("")}
              </select>
              <select class="select" id="cot-q-sel" aria-label="Select question">
                ${qs.map((q, i) => `<option value="${esc(q.id)}" ${q.id === curQ.id ? "selected" : ""}>Q${i + 1}: ${esc(q.id)}</option>`).join("")}
              </select>
              <button type="button" class="btn btn-sm" id="cot-prev" title="Previous question">&larr;</button>
              <button type="button" class="btn btn-sm" id="cot-next" title="Next question">&rarr;</button>
            </div>
          </div>

          <div class="permalink-bar">
            <div class="permalink-left">
              <span class="permalink-label">Direct Test Link</span>
              <a class="permalink-url" href="${esc(assetUrl(testRelLink))}" title="Clean external permalink to this exact Before/After test">${esc(testFullUrl)}</a>
            </div>
            <div style="display:flex;gap:6px;flex-wrap:wrap">
              ${recipeBtn(activeTarget.recipe_url, activeTarget.recipe_repo, "GitHub Recipe", "btn btn-sm")}
              <button type="button" class="btn btn-sm btn-primary copy-link-btn" data-copy-link="${esc(testRelLink)}">${LINK_SVG} Copy test link</button>
              <button type="button" class="btn btn-sm copy-link-btn" data-copy-link="logic/q/${esc(curQ.id)}/">${LINK_SVG} Copy Q${qIdx + 1} link</button>
            </div>
          </div>

          ${fixedCases.length ? `
            <div style="display:flex;flex-wrap:wrap;gap:6px;align-items:center;margin-bottom:14px">
              <span style="font-size:12px;color:var(--ink-muted);margin-right:4px">Jump to thinking-fixed misses:</span>
              ${fixedCases.map((fc) => {
                const isAct = fc.target === activeTarget.target && fc.qid === curQ.id;
                return `<button type="button" class="btn btn-sm ${isAct ? "btn-primary" : ""}" data-inspect-t="${esc(fc.target)}" data-inspect-q="${esc(fc.qid)}">${esc(fc.shortModel)}: ${esc(fc.qid)} (${esc(fc.gotOff)} &rarr; ${esc(fc.gotThink)})</button>`;
              }).join("")}
            </div>
          ` : ""}

          <div class="cot-prompt-box">
            <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px">
              <div>
                <span class="pill">Q${qIdx + 1}</span>
                <span class="mono" style="font-weight:700;margin-left:6px">${esc(curQ.id)}</span>
                <span style="font-size:12.5px;color:var(--ink-muted);margin-left:8px">${esc(curQ.category)}</span>
              </div>
              <span class="pill pill-pass">Ground Truth: ${esc(curQ.answer)}</span>
            </div>
            <div class="cot-prompt-text">${esc(curQ.prompt)}</div>
            <div style="margin-top:8px;font-size:12px;color:var(--ink-muted)"><strong>Why selected:</strong> ${esc(curQ.reason)}</div>
          </div>

          ${activeTranscript ? `
            <div class="cot-grid">
              <div class="cot-pane ${offPaneCls}">
                <div class="cot-pane-head">
                  <div class="cot-pane-title">
                    <span>Before: Thinking Off</span>
                    ${offT ? `<span class="pill ${offT.ok ? "pill-pass" : "pill-fail"}">${offT.ok ? "PASS" : "FAIL"}: got ${esc(offT.got)}</span>` : `<span class="pill">not run</span>`}
                  </div>
                  ${offT ? `<div class="cot-pane-meta"><span><strong>${questionTps(offT) !== null ? fmt(questionTps(offT), 1) + " tok/s" : "-"}</strong></span><span>&middot;</span><span>${fmt(offT.s, 2)} s</span><span>&middot;</span><span>${offT.tokens ?? "-"} tok</span><span>&middot;</span><span>finish: ${esc(offT.finish || "-")}</span></div>` : ""}
                </div>
                <div class="cot-section-label"><span>Model Reply (content)</span></div>
                <div class="cot-answer-block">${offT ? esc(offT.text || "(empty reply)") : "No thinking-off transcript recorded for this question."}</div>
              </div>

              <div class="cot-pane ${thPaneCls}">
                <div class="cot-pane-head">
                  <div class="cot-pane-title">
                    <span>After: Thinking On</span>
                    ${thT ? `<span class="pill ${wasFixed ? "pill-draft" : (thT.ok ? "pill-pass" : "pill-fail")}">${thT.ok ? "PASS" : "FAIL"}: got ${esc(thT.got)}</span>` : `<span class="pill">not run</span>`}
                  </div>
                  ${thT ? `<div class="cot-pane-meta"><span><strong>${questionTps(thT) !== null ? fmt(questionTps(thT), 1) + " tok/s" : "-"}</strong></span><span>&middot;</span><span>${fmt(thT.s, 2)} s</span><span>&middot;</span><span>${thT.tokens ?? "-"} tok</span><span>&middot;</span><span>${(thT.reasoning_chars || 0).toLocaleString()} think chars</span></div>` : ""}
                </div>
                <div class="cot-section-label">
                  <span style="color:var(--c-draft)">Chain of Thought (reasoning_content)</span>
                  <span>${thT ? `${(thT.reasoning_chars || 0).toLocaleString()} chars` : ""}</span>
                </div>
                <div class="cot-thinking-block">${thT && thT.reasoning ? esc(thT.reasoning) : "(no reasoning_content recorded)"}</div>
                <div class="cot-section-label"><span>Final Reply (content)</span></div>
                <div class="cot-answer-block">${thT ? esc(thT.text || "(empty reply)") : "No thinking-on transcript recorded for this question."}</div>
              </div>
            </div>
          ` : `<p class="card-sub">Full before/after transcripts are not archived for this target yet.</p>`}
        </section>`;
      })() : ""}

      ${activeTarget ? (() => {
        const lo = activeTarget.logic.off;
        const lt = activeTarget.logic.thinking;
        const offByQ = {};
        const thByQ = {};
        ((lo && lo.questions) || []).forEach((q) => { offByQ[q.id] = q; });
        ((lt && lt.questions) || []).forEach((q) => { thByQ[q.id] = q; });
        const fixed = qs.filter((q) => offByQ[q.id] && thByQ[q.id] && !offByQ[q.id].ok && thByQ[q.id].ok).map((q) => q.id);

        return `<section class="card">
          <div class="card-header">
            <div>
              <div style="display:flex;gap:8px;flex-wrap:wrap;margin-bottom:4px">
                ${hwBadge(activeTarget)}
                ${fixed.length ? `<span class="pill pill-draft">Thinking fixed ${fixed.length}: ${esc(fixed.join(", "))}</span>` : ""}
              </div>
              <h3 class="card-title">Per-Question Breakdown: ${esc(activeTarget.model_name)}</h3>
              <p class="card-sub">Thinking effort (reasoning characters per question) and side-by-side accuracy, latency, and token usage.</p>
            </div>
            <div style="display:flex;gap:8px;align-items:center">
              ${evaluated.length > 1 ? `<select class="select" id="logic-target-sel">
                ${evaluated.map((t) => `<option value="${esc(t.target)}" ${t.target === activeTarget.target ? "selected" : ""}>${esc(t.target)}</option>`).join("")}
              </select>` : ""}
              <a class="btn btn-sm" href="#/target/${encodeURIComponent(activeTarget.target)}">Open Full Dossier</a>
            </div>
          </div>

          <div style="margin-bottom:18px">
            <div class="kpi-label" style="margin-bottom:8px">Reasoning Effort per Question (Thinking-On Characters Logged)</div>
            <div class="chart-box" id="logic-think-bars"></div>
          </div>

          <div class="table-wrap">
            <table class="data-table">
              <thead>
                <tr>
                  <th class="num">#</th>
                  <th>Question ID &amp; Dimension</th>
                  <th class="num">Expected</th>
                  <th>Thinking Off</th>
                  <th>Thinking On</th>
                  <th>Delta</th>
                  <th class="num">Share</th>
                </tr>
              </thead>
              <tbody>
                ${qs.map((q, idx) => {
                  const ro = offByQ[q.id];
                  const rt = thByQ[q.id];
                  const po = ro ? ro.ok : (lo && lo.per_question ? lo.per_question[q.id] : null);
                  const pt = rt ? rt.ok : (lt && lt.per_question ? lt.per_question[q.id] : null);
                  const fmtSide = (r, ok, showThink) => {
                    if (ok === null || ok === undefined) return `<span class="delta-neu">-</span>`;
                    const badge = ok ? `<span class="pill pill-pass">PASS</span>` : `<span class="pill pill-fail">FAIL</span>`;
                    if (!r) return badge;
                    const tps = questionTps(r);
                    const tpsPart = tps !== null ? `${fmt(tps, 1)} tok/s, ` : "";
                    const extra = showThink ? `, ${(r.reasoning_chars || 0).toLocaleString()}c think` : "";
                    return `<div style="display:flex;align-items:center;gap:6px;flex-wrap:wrap">${badge}<span class="mono" style="font-size:11.5px;color:var(--ink-2)">got <strong>${esc(r.got)}</strong> (${tpsPart}${fmt(r.s, 1)}s, ${r.tokens ?? "-"} tok${extra})</span></div>`;
                  };
                  let delta = `<span class="delta-neu">-</span>`;
                  if (po !== null && po !== undefined && pt !== null && pt !== undefined) {
                    if (!po && pt) delta = `<span class="pill pill-draft">+thinking fixed</span>`;
                    else if (po && !pt) delta = `<span class="pill pill-fail">-thinking regressed</span>`;
                    else if (po && pt) delta = `<span class="pill pill-pass">both pass</span>`;
                    else delta = `<span class="pill pill-fail">both miss</span>`;
                  }
                  return `<tr class="row-clickable" data-inspect-t="${esc(activeTarget.target)}" data-inspect-q="${esc(q.id)}">
                    <td class="num">${idx + 1}</td>
                    <td>
                      <div class="mono" style="font-weight:600">${esc(q.id)}</div>
                      <div style="font-size:11.5px;color:var(--ink-muted)">${esc(q.category)}</div>
                    </td>
                    <td class="num" style="font-weight:700">${esc(q.answer)}</td>
                    <td>${fmtSide(ro, po, false)}</td>
                    <td>${fmtSide(rt, pt, true)}</td>
                    <td>${delta}</td>
                    <td class="num"><button type="button" class="icon-copy-btn" data-copy-link="logic/${esc(activeTarget.target)}/${esc(q.id)}/" title="Copy direct link to ${esc(activeTarget.target)} / ${esc(q.id)}">${LINK_SVG} Link</button></td>
                  </tr>`;
                }).join("")}
              </tbody>
            </table>
          </div>
        </section>`;
      })() : ""}

      <section class="card">
        <div class="card-header">
          <div>
            <h3 class="card-title">The 10-Question Logic Battery Reference</h3>
            <p class="card-sub">Every question is independently verified by exhaustive unit tests in <code>tests/test_logic.py</code> to guarantee a single provable answer.</p>
          </div>
        </div>
        <div>
          ${qs.map((q, idx) => `<details class="run-item ${deepLinkedQuestionOnly && q.id === state.logicQuestionId ? "run-targeted" : ""}" id="logic-ref-${esc(q.id)}" ${(deepLinkedQuestionOnly ? q.id === state.logicQuestionId : idx === 0) ? "open" : ""}>
            <summary>
              <div style="display:flex;align-items:center;gap:10px;flex-wrap:wrap">
                <span class="pill">${idx + 1}</span>
                <span class="mono" style="font-weight:700">${esc(q.id)}</span>
                <span style="color:var(--ink-2)">${esc(q.category)}</span>
              </div>
              <div style="display:flex;align-items:center;gap:8px;flex-wrap:wrap">
                <span class="pill pill-pass">Answer: ${esc(q.answer)}</span>
                <button type="button" class="icon-copy-btn" data-copy-link="logic/q/${esc(q.id)}/" title="Copy direct link to question ${esc(q.id)}">${LINK_SVG} Link</button>
              </div>
            </summary>
            <div class="run-body">
              <div style="font-size:13px;color:var(--ink-2)"><strong>Why selected:</strong> ${esc(q.reason)}</div>
              <pre class="mono" style="margin:0;padding:12px 14px;border-radius:10px;background:var(--bg-elev);border:1px solid var(--border);white-space:pre-wrap;font-size:12px;color:var(--ink)">${esc(q.prompt)}</pre>
            </div>
          </details>`).join("")}
        </div>
      </section>
    </div>`;

    if (activeTarget && activeTarget.logic.thinking && activeTarget.logic.thinking.questions) {
      const lo = activeTarget.logic.off;
      const offMap = {};
      ((lo && lo.questions) || []).forEach((q) => { offMap[q.id] = q; });
      const barRows = activeTarget.logic.thinking.questions
        .map((q) => {
          const wasFixed = offMap[q.id] && !offMap[q.id].ok && q.ok;
          return {
            label: q.id,
            value: q.reasoning_chars || 0,
            valueText: `${(q.reasoning_chars || 0).toLocaleString()} chars`,
            deltaText: wasFixed ? "+thinking fixed" : (q.ok ? `${fmt(q.s, 1)}s` : "MISS"),
            deltaColor: wasFixed ? "var(--c-draft)" : (q.ok ? "var(--c-pass)" : "var(--c-fail)"),
            color: wasFixed ? "var(--c-draft)" : (q.ok ? C.hwColor(activeTarget.hw_key) : "var(--c-fail)"),
            tooltip: `<div class="tt-title">${esc(q.id)}</div>
                      <div class="tt-row"><span>Thinking chars</span><strong>${(q.reasoning_chars || 0).toLocaleString()}</strong></div>
                      <div class="tt-row"><span>Completion tokens</span><strong>${q.tokens ?? "-"}</strong></div>
                      <div class="tt-row"><span>Latency</span><strong>${fmt(q.s, 2)} s</strong></div>
                      <div class="tt-row"><span>Result</span><strong>${q.ok ? "PASS" : "FAIL"} (got ${esc(q.got)}, want ${esc(q.want)})</strong></div>`,
          };
        })
        .sort((a, b) => b.value - a.value);

      C.horizontalBars(document.getElementById("logic-think-bars"), barRows, {
        labelW: 190,
        rightW: 215,
        rowH: 29,
        width: 820,
        ariaLabel: "Reasoning effort per logic question",
      });
    }

    function syncLogicUrl() {
      if (state.logicSelected && state.logicQuestionId) {
        syncHash(`#/logic/${encodeURIComponent(state.logicSelected)}/${encodeURIComponent(state.logicQuestionId)}`);
      }
    }

    app.querySelectorAll("[data-logic-sel]").forEach((tr) => {
      tr.addEventListener("click", () => {
        state.logicSelected = tr.dataset.logicSel;
        const matchFix = fixedCases.find((f) => f.target === state.logicSelected);
        if (matchFix) state.logicQuestionId = matchFix.qid;
        syncLogicUrl();
        renderLogic(app);
      });
    });
    const sel = document.getElementById("logic-target-sel");
    if (sel) {
      sel.addEventListener("change", () => {
        state.logicSelected = sel.value;
        syncLogicUrl();
        renderLogic(app);
      });
    }
    const cotTSel = document.getElementById("cot-target-sel");
    if (cotTSel) {
      cotTSel.addEventListener("change", () => {
        state.logicSelected = cotTSel.value;
        syncLogicUrl();
        renderLogic(app);
      });
    }
    const cotQSel = document.getElementById("cot-q-sel");
    if (cotQSel) {
      cotQSel.addEventListener("change", () => {
        state.logicQuestionId = cotQSel.value;
        syncLogicUrl();
        renderLogic(app);
      });
    }
    const prevBtn = document.getElementById("cot-prev");
    const nextBtn = document.getElementById("cot-next");
    if (prevBtn && nextBtn && qs.length) {
      const curIdx = Math.max(0, qs.findIndex((q) => q.id === state.logicQuestionId));
      prevBtn.addEventListener("click", () => {
        state.logicQuestionId = qs[(curIdx - 1 + qs.length) % qs.length].id;
        syncLogicUrl();
        renderLogic(app);
      });
      nextBtn.addEventListener("click", () => {
        state.logicQuestionId = qs[(curIdx + 1) % qs.length].id;
        syncLogicUrl();
        renderLogic(app);
      });
    }
    app.querySelectorAll("[data-inspect-t][data-inspect-q]").forEach((el) => {
      el.addEventListener("click", async () => {
        state.logicSelected = el.dataset.inspectT;
        state.logicQuestionId = el.dataset.inspectQ;
        syncLogicUrl();
        await renderLogic(app);
        scrollToEl(document.getElementById("logic-cot-inspector"));
      });
    });

    bindCopyButtons(app);
    if (wasDeepLinked) {
      scrollToEl(document.getElementById("logic-cot-inspector"));
    }
  }

  /* VIEW: ALL TESTED MODELS DIRECTORY & PER-MODEL DETAIL PAGES */

  function renderModels(app) {
    const d = state.data;
    const allModels = d.models || [];
    const latestDay = (d.meta && d.meta.date_max) || "";

    const hwOpts = [
      ["all", "All Hardware"],
      ["m5", "Apple M5 Ultra"],
      ["m5-512-x2", "2x M5 Ultra"],
      ["rtx-5090", "RTX 5090"],
      ["dgx-spark-x4", "4x DGX Spark"],
      ["dgx-spark-x2", "2x DGX Spark"],
      ["other-gpu", "4090 / 4080S / GB10"],
    ];
    const modOpts = [
      ["all", "All Modalities"],
      ["llm", "LLM / Vision"],
      ["ocr", "OCR"],
      ["speech", "Speech"],
      ["music", "Music"],
      ["image", "Image"],
    ];

    app.innerHTML = `<div class="view-enter">
      <div class="section-head" style="margin-top:0">
        <div>
          <h2>All Tested Models</h2>
          <p>Every model benchmarked by <code>recipe-harness</code> (${allModels.length} models across ${d.meta.total_targets} configurations and ${d.meta.total_runs} runs). Click any model to open its dedicated page with hardware configs, speed trends, logic/speculative breakdowns, and GitHub recipes.</p>
        </div>
        <div style="display:flex;gap:8px;flex-wrap:wrap;align-items:center">
          <span class="pill" id="models-count-pill"></span>
          <div class="seg-group" id="models-view-group">
            <button type="button" class="seg-btn ${state.modelsView === "cards" ? "active" : ""}" data-mview="cards">Cards</button>
            <button type="button" class="seg-btn ${state.modelsView === "table" ? "active" : ""}" data-mview="table">Table</button>
          </div>
          <button type="button" class="btn btn-sm copy-link-btn" data-copy-link="models/">${LINK_SVG} Copy page link</button>
        </div>
      </div>

      <div class="card" style="padding:16px 18px;margin-bottom:18px">
        <div class="control-bar" style="margin-bottom:10px">
          <input type="search" class="input input-search" id="models-q" placeholder="Filter models by name, variant, quant, recipe, or hardware (e.g. ergo, cyber-frost, 5090, m5)..." value="${esc(state.modelsQuery)}">
          <select class="select" id="models-sort" aria-label="Sort models">
            <option value="newest" ${state.modelsSort === "newest" ? "selected" : ""}>Sort: Newest Tested</option>
            <option value="name" ${state.modelsSort === "name" ? "selected" : ""}>Sort: Alphabetical (A-Z)</option>
            <option value="speed" ${state.modelsSort === "speed" ? "selected" : ""}>Sort: Fastest 1-Stream</option>
            <option value="runs" ${state.modelsSort === "runs" ? "selected" : ""}>Sort: Most Runs</option>
            <option value="logic" ${state.modelsSort === "logic" ? "selected" : ""}>Sort: 10-Q Logic Score</option>
          </select>
        </div>
        <div class="control-bar" style="margin-bottom:0">
          <div class="seg-group" id="models-hw-group">
            ${hwOpts.map(([k, l]) => `<button type="button" class="seg-btn ${state.modelsHw === k ? "active" : ""}" data-mhw="${k}">${l}</button>`).join("")}
          </div>
          <div class="seg-group" id="models-mod-group">
            ${modOpts.map(([k, l]) => `<button type="button" class="seg-btn ${state.modelsModality === k ? "active" : ""}" data-mmod="${k}">${l}</button>`).join("")}
          </div>
        </div>
      </div>

      <div id="models-body"></div>
    </div>`;

    function matchHw(mod, hwFilter) {
      if (hwFilter === "all") return true;
      const keys = (mod.hardware || []).map((h) => h.hw_key);
      if (hwFilter === "m5") return keys.some((k) => k.startsWith("m5"));
      if (hwFilter === "m5-512-x2") return keys.includes("m5-512-x2");
      if (hwFilter === "rtx-5090") return keys.includes("rtx-5090");
      if (hwFilter === "dgx-spark-x4") return keys.includes("dgx-spark-x4");
      if (hwFilter === "dgx-spark-x2") return keys.includes("dgx-spark-x2");
      if (hwFilter === "other-gpu") return keys.some((k) => ["rtx-4090", "rtx-4080", "gb10-1x"].includes(k));
      return true;
    }

    function filteredModels() {
      const q = state.modelsQuery.trim().toLowerCase();
      return allModels
        .filter((mod) => {
          if (state.modelsModality !== "all" && mod.modality !== state.modelsModality) return false;
          if (!matchHw(mod, state.modelsHw)) return false;
          if (q) {
            const mTargets = (mod.targets || []).map((id) => state.byId[id]).filter(Boolean);
            const hay = [
              mod.name,
              mod.slug,
              mod.tagline,
              mod.modality,
              ...(mod.hardware || []).map((h) => h.hw_short),
              ...(mod.engines || []),
              ...(mod.weights && mod.weights.types ? mod.weights.types.map((wt) => `${wt.short} ${wt.label}`) : []),
              (mod.weights && mod.weights.params) || "",
              ...(mod.recipes || []).map((r) => r.repo),
              ...mTargets.map((t) => `${t.target} ${t.model_name} ${t.hardware} ${t.description} ${(t.weights && t.weights.type) || ""} ${getTargetGames(t).map((g) => `${g.scene_id} ${g.scene_title || ""} torchlight`).join(" ")}`),
            ].join(" ").toLowerCase();
            if (!hay.includes(q)) return false;
          }
          return true;
        })
        .sort((a, b) => {
          if (state.modelsSort === "name") return a.name.localeCompare(b.name);
          if (state.modelsSort === "speed") {
            const av = a.best_speed && a.best_speed.unit === "tok/s" ? a.best_speed.value : -1;
            const bv = b.best_speed && b.best_speed.unit === "tok/s" ? b.best_speed.value : -1;
            return bv - av || b.runs_count - a.runs_count;
          }
          if (state.modelsSort === "runs") return b.runs_count - a.runs_count || a.name.localeCompare(b.name);
          if (state.modelsSort === "logic") {
            const al = a.best_logic && a.best_logic.think_n ? (a.best_logic.think_right / a.best_logic.think_n) * 100 + (a.best_logic.off_n ? (a.best_logic.off_right / a.best_logic.off_n) : 0) : -1;
            const bl = b.best_logic && b.best_logic.think_n ? (b.best_logic.think_right / b.best_logic.think_n) * 100 + (b.best_logic.off_n ? (b.best_logic.off_right / b.best_logic.off_n) : 0) : -1;
            return bl - al || (b.last_started || "").localeCompare(a.last_started || "");
          }
          return (b.last_started || b.last_date || "").localeCompare(a.last_started || a.last_date || "") || b.runs_count - a.runs_count;
        });
    }

    function drawModels() {
      const list = filteredModels();
      document.getElementById("models-count-pill").textContent = `${list.length} of ${allModels.length} models`;
      const body = document.getElementById("models-body");

      if (!list.length) {
        body.innerHTML = `<div class="card" style="text-align:center;padding:36px;color:var(--ink-muted)">No tested models match the active filters.</div>`;
        return;
      }

      if (state.modelsView === "table") {
        body.innerHTML = `<div class="table-wrap"><table class="data-table">
          <thead>
            <tr>
              <th>Model</th>
              <th>Type / Quants</th>
              <th class="num">Weight Size</th>
              <th class="num">Disk Storage</th>
              <th>Hardware Tested</th>
              <th class="num">Best 1-Stream</th>
              <th class="num">Speculative</th>
              <th>Logic / Quality</th>
              <th class="num">Configs / Runs</th>
              <th>Recipes</th>
              <th class="num">Measured</th>
              <th class="num">Details</th>
            </tr>
          </thead>
          <tbody>
            ${list.map((mod) => {
              const bs = mod.best_speed;
              const bsp = mod.best_speculative;
              const bl = mod.best_logic;
              const bq = mod.best_quality;
              const bv = mod.best_vision;
              const qualPills = [];
              if (bl && bl.think_n) {
                const txt = bl.off_n ? `logic ${bl.off_right}/${bl.off_n} -> ${bl.think_right}/${bl.think_n}` : `logic ${bl.think_right}/${bl.think_n}`;
                qualPills.push(`<span class="pill ${bl.think_right === bl.think_n ? "pill-pass" : "pill-warn"}">${esc(txt)}</span>`);
              }
              if (bv && !bv.skipped && bv.n) {
                qualPills.push(`<span class="pill ${bv.right === bv.n ? "pill-pass" : "pill-warn"}">vis ${bv.right}/${bv.n}</span>`);
              }
              if (bq && bq.composite !== null) {
                qualPills.push(`<span class="pill pill-pass">avg ${fmt(bq.composite, 1)}%</span>`);
              }
              if (Array.isArray(mod.games) && mod.games.length) {
                const gOk = mod.games.some((g) => g && g.ok);
                qualPills.push(`<span class="pill ${gOk ? "pill-pass" : "pill-warn"}" title="Playable Torchlight Depths 3D game benchmark">Torchlight ${gOk ? "PASS" : "Live"}</span>`);
              }
              const specCell = bsp && bsp.speedup
                ? `<span class="pill pill-draft">${fmt(bsp.speedup, 2)}x</span>`
                : bsp && bsp.tokens_a_round
                ? `<span class="pill pill-draft">${fmt(bsp.tokens_a_round, 2)}/rnd</span>`
                : `<span class="delta-neu">-</span>`;
              const recCell = mod.recipes && mod.recipes.length
                ? recipePill(
                    mod.recipes[0].url,
                    mod.recipes.map((r) => r.repo).join(", "),
                    mod.recipes.length === 1 ? "GitHub" : `${mod.recipes.length} recipes`
                  )
                : `<span class="delta-neu">-</span>`;
              const mw = mod.weights || {};
              const mTypes = Array.isArray(mw.types) ? mw.types : [];
              const typesHtml = mTypes.length
                ? `<div class="suite-pills">${mTypes.slice(0, 3).map((x) => `<span class="wt-badge wt-${esc(x.kind || "other")}" title="${esc(x.label || x.short)}">${esc(x.short)}</span>`).join("")}${mTypes.length > 3 ? `<span class="pill">+${mTypes.length - 3}</span>` : ""}</div>`
                : `<span class="delta-neu">-</span>`;
              const wtRange = fmtGibRange(mw.weight_min_gib, mw.weight_max_gib);
              const diskRange = fmtGibRange(mw.disk_min_gib, mw.disk_max_gib);
              return `<tr class="row-clickable" data-mslug="${esc(mod.slug)}">
                <td style="max-width:240px">
                  <div class="model-cell">
                    <span class="model-cell-title" style="white-space:normal">${esc(mod.name)} ${mod.modality !== "llm" ? `<span class="pill pill-info" style="font-size:10px;margin-left:4px">${esc(mod.modality)}</span>` : ""}</span>
                    <span class="model-cell-id" style="max-width:225px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap">${esc(mod.tagline)}</span>
                  </div>
                </td>
                <td style="max-width:190px">${typesHtml}</td>
                <td class="num" style="white-space:nowrap">
                  <div class="mono" style="font-weight:600">${esc(wtRange)}</div>
                  ${mw.params ? `<div class="mono" style="font-size:10.5px;color:var(--ink-muted)">${esc(mw.params)}</div>` : ""}
                </td>
                <td class="num mono" style="white-space:nowrap">${esc(diskRange)}</td>
                <td style="max-width:200px"><div class="model-hw-row">${(mod.hardware || []).map((h) => hwBadge(h)).join("")}</div></td>
                <td class="num" style="font-weight:700;white-space:nowrap">${bs ? `${fmt(bs.value, bs.source === "ocr" ? 0 : 1)} <span style="font-size:11px;color:var(--ink-muted)">${esc(bs.unit)}</span>` : "-"}</td>
                <td class="num">${specCell}</td>
                <td><div class="suite-pills">${qualPills.join("") || `<span class="delta-neu">-</span>`}</div></td>
                <td class="num" style="white-space:nowrap">${mod.target_count} / ${mod.runs_count}</td>
                <td onclick="event.stopPropagation()">${recCell}</td>
                <td class="num" style="color:var(--ink-muted);white-space:nowrap">${esc(mod.last_date)}</td>
                <td class="num" onclick="event.stopPropagation()"><a class="btn btn-sm" style="padding:3px 9px;font-size:11px;white-space:nowrap" href="#/models/${encodeURIComponent(mod.slug)}">Details &rarr;</a></td>
              </tr>`;
            }).join("")}
          </tbody>
        </table></div>`;
      } else {
        body.innerHTML = `<div class="model-grid">
          ${list.map((mod) => {
            const bs = mod.best_speed;
            const bsp = mod.best_speculative;
            const bl = mod.best_logic;
            const bq = mod.best_quality;
            const bv = mod.best_vision;
            const isRecent = latestDay && mod.last_date && mod.last_date >= latestDay.slice(0, 8) + String(Math.max(1, Number(latestDay.slice(8, 10)) - 1)).padStart(2, "0");

            const modTargets = (mod.targets || []).map((tid) => state.byId[tid]).filter(Boolean);
            const modGameCount = modTargets.reduce((s, tt) => s + getTargetGames(tt).length, 0);
            const modGpuCount = modTargets.reduce((s, tt) => s + getTargetGpuShaders(tt).length, 0);
            const modVoxCount = modTargets.reduce((s, tt) => s + getTargetVoxels(tt).length, 0);
            const isRefMod = modTargets.length > 0 && modTargets.every((tt) => isReferenceTarget(tt));

            let speedLabel = "Best Speed";
            let speedVal = bs ? `${fmt(bs.value, bs.source === "ocr" ? 0 : 1)} ${bs.unit}` : "-";
            let speedSub = bs ? `${bs.source} · ${bs.hw_short}` : mod.modality;
            if (!bs && modGameCount > 0 && modGpuCount === 0) {
              speedLabel = "3D Games";
              speedVal = isRefMod ? "Torchlight Ref" : `${modGameCount} game`;
              speedSub = "Torchlight Depths";
            } else if (!bs && modGpuCount > 0) {
              speedLabel = "GPU Demos";
              speedVal = isRefMod ? `${modGpuCount}/${modGpuCount} Ref` : `${modGpuCount} demos`;
              speedSub = "WebGL2 shaders";
            }

            let qualLabel = "Quality";
            let qualVal = "-";
            let qualSub = "measured";
            if (bl && bl.think_n) {
              qualLabel = "10-Q Logic";
              qualVal = bl.off_n ? `${bl.off_right}/${bl.off_n} -> ${bl.think_right}/${bl.think_n}` : `${bl.think_right}/${bl.think_n}`;
              qualSub = bl.think_tps ? `think ${fmt(bl.think_tps, 1)} tok/s` : "thinking gate";
            } else if (bq && bq.composite !== null) {
              qualLabel = "Suite Avg";
              qualVal = `${fmt(bq.composite, 1)}%`;
              qualSub = `${bq.composite_n} core suites`;
            } else if (modVoxCount > 0) {
              qualLabel = "3D Voxels";
              qualVal = isRefMod ? `${modVoxCount}/${modVoxCount} Ref` : `${modVoxCount} scenes`;
              qualSub = "diorama + 90s demo";
            } else if (mod.modality === "speech") {
              qualLabel = "Speech";
              qualVal = mod.best_peak_agg ? `${fmt(mod.best_peak_agg.value, 1)}x RT` : "TTS + edit";
              qualSub = "4x concurrent";
            } else if (mod.modality === "ocr") {
              qualLabel = "Document OCR";
              qualVal = `${mod.hardware.length} GPUs`;
              qualSub = "bf16 parity";
            }

            let thirdLabel = "Speculative";
            let thirdVal = "-";
            let thirdSub = ctxFmt(mod.capabilities && mod.capabilities.max_context) || `${mod.target_count} ${mod.target_count === 1 ? "config" : "configs"}`;
            if (bsp && bsp.speedup) {
              thirdVal = `${fmt(bsp.speedup, 2)}x`;
              thirdSub = bsp.parity_total ? `${bsp.parity_passed}/${bsp.parity_total} exact` : "drafted speedup";
            } else if (bsp && bsp.tokens_a_round) {
              thirdVal = `${fmt(bsp.tokens_a_round, 2)}/rnd`;
              thirdSub = bsp.accept_rate ? `${Math.round(bsp.accept_rate * 100)}% accept` : "engine rounds";
            } else if (bv && !bv.skipped && bv.n) {
              thirdLabel = "Vision";
              thirdVal = `${bv.right}/${bv.n}`;
              thirdSub = "multimodal check";
            } else if (isRefMod && (modGpuCount > 0 || modVoxCount > 0)) {
              thirdLabel = "Role";
              thirdVal = "Baseline";
              thirdSub = "visual reference";
            } else if (mod.capabilities && mod.capabilities.max_context) {
              thirdLabel = "Context";
              thirdVal = ctxFmt(mod.capabilities.max_context);
              thirdSub = mod.capabilities.vision ? "vision + text" : "text window";
            }

            const firstRec = mod.recipes && mod.recipes.length ? mod.recipes[0] : null;
            const mw = mod.weights || {};
            const mTypes = Array.isArray(mw.types) ? mw.types : [];
            const wtRange = fmtGibRange(mw.weight_min_gib, mw.weight_max_gib);
            const diskRange = fmtGibRange(mw.disk_min_gib, mw.disk_max_gib);
            return `<article class="model-card" data-mslug="${esc(mod.slug)}">
              <div class="model-card-top">
                <div>
                  <h3 class="model-card-title">${esc(mod.name)}</h3>
                  <div style="display:flex;gap:5px;flex-wrap:wrap;margin-top:6px">
                    ${isRecent ? `<span class="pill pill-pass" style="font-size:10px;padding:1px 6px">NEW</span>` : ""}
                    ${mod.modality !== "llm" ? `<span class="pill pill-info" style="font-size:10px;padding:1px 6px">${esc(mod.modality.toUpperCase())}</span>` : ""}
                    ${mw.params ? `<span class="pill" style="font-size:10px;padding:1px 6px">${esc(mw.params)}</span>` : ""}
                    ${modGameCount > 0 ? `<span class="pill pill-pass" style="font-size:10px;padding:1px 6px">Torchlight 3D</span>` : ""}
                    <span class="pill" style="font-size:10px;padding:1px 6px">${mod.target_count} ${mod.target_count === 1 ? "config" : "configs"} &middot; ${mod.runs_count} ${mod.runs_count === 1 ? "run" : "runs"}</span>
                  </div>
                </div>
                <span class="mono" style="font-size:11px;color:var(--ink-muted);white-space:nowrap">${esc(mod.last_date)}</span>
              </div>

              <p class="model-card-tagline">${esc(mod.tagline)}</p>

              <div class="model-hw-row">
                ${(mod.hardware || []).map((h) => hwBadge(h)).join("")}
                ${mTypes.slice(0, 4).map((x) => `<span class="wt-badge wt-${esc(x.kind || "other")}" title="${esc(x.label || x.short)}">${esc(x.short)}</span>`).join("")}
                ${mTypes.length > 4 ? `<span class="pill" style="font-size:10px;padding:1px 6px">+${mTypes.length - 4} quants</span>` : ""}
              </div>

              ${(wtRange !== "-" || diskRange !== "-") ? `
              <div class="model-storage-strip">
                <span class="storage-kv"><span class="storage-k">Weights</span> <span class="storage-v">${esc(wtRange)}</span></span>
                <span class="storage-sep">&middot;</span>
                <span class="storage-kv"><span class="storage-k">Disk</span> <span class="storage-v">${esc(diskRange)}</span></span>
              </div>` : ""}

              <div class="model-mini-kpis">
                <div class="model-mini-kpi">
                  <span class="model-mini-label">${esc(speedLabel)}</span>
                  <span class="model-mini-val" style="color:${bs ? C.hwColor(bs.hw_key) : (isRefMod ? "#fbbf24" : "var(--ink)")}">${esc(speedVal)}</span>
                  <span class="model-mini-sub">${esc(speedSub)}</span>
                </div>
                <div class="model-mini-kpi">
                  <span class="model-mini-label">${esc(qualLabel)}</span>
                  <span class="model-mini-val" style="color:${(bl && bl.think_right === bl.think_n) || (isRefMod && modVoxCount > 0) ? "var(--c-pass)" : "var(--ink)"}">${esc(qualVal)}</span>
                  <span class="model-mini-sub">${esc(qualSub)}</span>
                </div>
                <div class="model-mini-kpi">
                  <span class="model-mini-label">${esc(thirdLabel)}</span>
                  <span class="model-mini-val" style="color:${bsp ? "var(--c-draft)" : "var(--ink)"}">${esc(thirdVal)}</span>
                  <span class="model-mini-sub">${esc(thirdSub)}</span>
                </div>
              </div>

              <div class="model-card-foot">
                <div style="display:flex;gap:5px;align-items:center;flex-wrap:wrap" onclick="event.stopPropagation()">
                  ${firstRec ? recipePill(firstRec.url, firstRec.repo, mod.recipes.length > 1 ? `${mod.recipes.length} GitHub recipes` : firstRec.repo.split("/")[1]) : `<span class="mono" style="font-size:11px;color:var(--ink-muted)">No published recipe yet</span>`}
                </div>
                <span class="model-card-cta">Model details &rarr;</span>
              </div>
            </article>`;
          }).join("")}
        </div>`;
      }

      body.querySelectorAll("[data-mslug]").forEach((el) => {
        el.addEventListener("click", () => openModel(el.dataset.mslug));
      });
    }

    document.getElementById("models-q").addEventListener("input", (e) => {
      state.modelsQuery = e.target.value;
      drawModels();
    });
    document.getElementById("models-sort").addEventListener("change", (e) => {
      state.modelsSort = e.target.value;
      drawModels();
    });
    app.querySelectorAll("#models-hw-group .seg-btn").forEach((btn) => {
      btn.addEventListener("click", () => {
        state.modelsHw = btn.dataset.mhw;
        app.querySelectorAll("#models-hw-group .seg-btn").forEach((b) => b.classList.toggle("active", b === btn));
        drawModels();
      });
    });
    app.querySelectorAll("#models-mod-group .seg-btn").forEach((btn) => {
      btn.addEventListener("click", () => {
        state.modelsModality = btn.dataset.mmod;
        app.querySelectorAll("#models-mod-group .seg-btn").forEach((b) => b.classList.toggle("active", b === btn));
        drawModels();
      });
    });
    app.querySelectorAll("#models-view-group .seg-btn").forEach((btn) => {
      btn.addEventListener("click", () => {
        state.modelsView = btn.dataset.mview;
        app.querySelectorAll("#models-view-group .seg-btn").forEach((b) => b.classList.toggle("active", b === btn));
        drawModels();
      });
    });

    bindCopyButtons(app);
    drawModels();
  }

  async function renderModelDetail(app, slug) {
    const mod = state.modelsBySlug[slug];
    if (!mod) {
      app.innerHTML = `<div class="card">
        <h3 class="card-title">Model not found: <code>${esc(slug)}</code></h3>
        <p class="card-sub">Return to <a href="#/models">All Tested Models</a> to browse every benchmarked model.</p>
      </div>`;
      return;
    }

    const members = (mod.targets || []).map((id) => state.byId[id]).filter(Boolean);
    const primary = state.byId[mod.primary_target] || members[0];
    const singleTarget = members.length === 1 ? primary : null;

    // For single-target models (such as Amazon Ergo 1.1T), lazy-load full run history so every run is visible right here
    let primaryDetail = null;
    if (singleTarget) {
      primaryDetail = state.detailCache[singleTarget.target];
      if (!primaryDetail) {
        try {
          const resp = await fetch(assetUrl(`data/targets/${encodeURIComponent(singleTarget.target)}.json`));
          if (resp.ok) {
            primaryDetail = await resp.json();
            state.detailCache[singleTarget.target] = primaryDetail;
          }
        } catch (e) {
          console.error(e);
        }
      }
    }

    const cmpIds = members.filter((t) => !t.experimental).slice(0, 4).map((t) => t.target);
    const bs = mod.best_speed;
    const bp = mod.best_peak_agg;
    const bsp = mod.best_speculative;
    const bl = mod.best_logic;
    const bq = mod.best_quality;
    const bv = mod.best_vision;
    const caps = [];
    if (mod.capabilities && mod.capabilities.max_context) caps.push(`<span class="pill pill-info">${mod.capabilities.max_context.toLocaleString()} ctx</span>`);
    if (mod.capabilities && mod.capabilities.vision) caps.push(`<span class="pill pill-pass">vision</span>`);
    if (mod.capabilities && mod.capabilities.reasoning) caps.push(`<span class="pill">reasoning</span>`);
    if (mod.capabilities && mod.capabilities.tools) caps.push(`<span class="pill">tools</span>`);
    if (mod.capabilities && mod.capabilities.structures) caps.push(`<span class="pill">structured</span>`);
    if (mod.capabilities && mod.capabilities.speech) caps.push(`<span class="pill pill-draft">speech</span>`);

    const gameTargets = members.filter((m) => getTargetGames(m).length > 0);
    let heroGameUrl = "";
    let heroGamePassed = false;
    for (const gt of gameTargets) {
      for (const gm of getTargetGames(gt)) {
        const ev = evalDemoEntry(gt, gm);
        if (ev.passCount > 0) heroGamePassed = true;
        if (!heroGameUrl && ev.bestMode && ev.bestMode.html_file && (ev.isRef || ev.renderedCount > 0)) {
          heroGameUrl = assetUrl(ev.bestMode.html_file);
        }
      }
    }
    if (gameTargets.length) {
      caps.push(`<span class="pill ${heroGamePassed ? "pill-pass" : "pill-warn"}">Torchlight Depths</span>`);
    }

    // Pick best representative targets for embedded Logic, Speculative, Vision, and Trend cards
    const logicTarget = bl ? state.byId[bl.target] : members.find((t) => t.logic && (t.logic.off || t.logic.thinking));
    const specTarget = bsp && bsp.speedup ? state.byId[bsp.target] : members.find((t) => t.speculative && t.speculative.by_phase);
    const visTarget = bv ? state.byId[bv.target] : members.find((t) => t.vision);
    const trendTarget = primary && primary.trend && primary.trend.length >= 2 ? primary : members.find((t) => t.trend && t.trend.length >= 2);

    // Cross-variant horizontal bar rows (when >= 2 configurations have measured speed)
    const variantBars = members
      .map((t) => {
        const hs = targetHeadlineSpeed(t);
        if (!hs) return null;
        return {
          label: t.target,
          value: hs.value,
          valueText: `${fmt(hs.value, t.modality === "ocr" ? 0 : 1)} ${hs.unit}`,
          deltaText: t.hw_short,
          hw_key: t.hw_key,
          target: t.target,
          tooltip: `<div class="tt-title">${esc(t.model_name)}</div>
                    <div class="tt-row"><span>Target</span><strong>${esc(t.target)}</strong></div>
                    ${t.weights && t.weights.type ? `<div class="tt-row"><span>Type</span><strong>${esc(t.weights.type)}</strong></div>` : ""}
                    ${t.weights && t.weights.weight_gib !== null && t.weights.weight_gib !== undefined ? `<div class="tt-row"><span>Weight Size</span><strong>${esc(fmtGib(t.weights.weight_gib))}</strong></div>` : ""}
                    ${t.weights && t.weights.disk_gib !== null && t.weights.disk_gib !== undefined ? `<div class="tt-row"><span>Disk Storage</span><strong>${esc(fmtGib(t.weights.disk_gib))}</strong></div>` : ""}
                    <div class="tt-row"><span>Hardware</span><strong>${esc(t.hw_short)}</strong></div>
                    <div class="tt-row"><span>1-Stream</span><strong>${fmt(hs.value, 1)} ${esc(hs.unit)}</strong></div>`,
        };
      })
      .filter(Boolean)
      .sort((a, b) => b.value - a.value);

    const singleRuns = primaryDetail ? primaryDetail.runs : [];
    const mw = mod.weights || {};
    const mTypes = Array.isArray(mw.types) ? mw.types : [];
    const mWtRange = fmtGibRange(mw.weight_min_gib, mw.weight_max_gib);
    const mDiskRange = fmtGibRange(mw.disk_min_gib, mw.disk_max_gib);

    app.innerHTML = `<div class="view-enter">
      <section class="dossier-hero">
        <div class="breadcrumb">
          <a href="#/models">Models</a> / <span>${esc(mod.name)}</span>
        </div>
        <div class="dossier-title-row">
          <div>
            <h1>${esc(mod.name)}</h1>
            <p class="dossier-desc">${esc(mod.tagline)}</p>
            <div class="cap-row">
              ${(mod.hardware || []).map((h) => hwBadge(h)).join("")}
              ${mTypes.map((x) => `<span class="wt-badge wt-${esc(x.kind || "other")}" title="${esc(x.label || x.short)}">${esc(x.short)}</span>`).join("")}
              ${mw.params ? `<span class="pill">${esc(mw.params)} params</span>` : ""}
              ${mWtRange !== "-" ? `<span class="pill">weights: ${esc(mWtRange)}</span>` : ""}
              ${mDiskRange !== "-" ? `<span class="pill">disk: ${esc(mDiskRange)}</span>` : ""}
              ${(mod.engines || []).map((e) => `<span class="pill">${esc(e)}</span>`).join("")}
              ${caps.join("")}
            </div>
            ${mod.recipes && mod.recipes.length > 1 ? `
              <div style="display:flex;gap:6px;flex-wrap:wrap;align-items:center;margin-top:10px">
                <span class="mono" style="font-size:11px;color:var(--ink-muted)">GitHub Recipes:</span>
                ${mod.recipes.map((r) => recipePill(r.url, r.repo, r.repo)).join("")}
              </div>
            ` : ""}
          </div>
          <div style="display:flex;gap:8px;flex-wrap:wrap">
            ${heroGameUrl ? `<a class="btn btn-primary" href="${esc(heroGameUrl)}" target="_blank" rel="noopener">&#9654; Play Torchlight Depths</a>` : ""}
            ${mod.recipes && mod.recipes.length === 1 ? recipeBtn(mod.recipes[0].url, mod.recipes[0].repo, "GitHub Recipe", heroGameUrl ? "btn" : "btn btn-primary") : ""}
            <button type="button" class="btn copy-link-btn" data-copy-link="models/${esc(mod.slug)}/">${LINK_SVG} Copy model link</button>
            ${cmpIds.length >= 2 ? `<a class="btn" href="#/compare?t=${encodeURIComponent(cmpIds.join(","))}">Compare Variants (${cmpIds.length})</a>` : ""}
            ${bl && bl.has_transcripts ? `<a class="btn" href="#/logic/${encodeURIComponent(bl.target)}">10-Q Logic + CoT</a>` : ""}
            ${singleTarget ? `<a class="btn" href="#/target/${encodeURIComponent(singleTarget.target)}">Full Target Dossier &rarr;</a>` : ""}
          </div>
        </div>
      </section>

      <section class="kpi-grid">
        <div class="kpi-card">
          <span class="kpi-label">Fastest 1-Stream</span>
          <span class="kpi-value" style="color:${bs ? C.hwColor(bs.hw_key) : "var(--ink)"}">${bs ? fmt(bs.value, bs.source === "ocr" ? 0 : 1) + `<span class="kpi-unit">${esc(bs.unit)}</span>` : "-"}</span>
          <span class="kpi-sub">${bs ? `${esc(bs.source)} &middot; ${esc(bs.hw_short)}` : esc(mod.modality)}</span>
        </div>
        <div class="kpi-card">
          <span class="kpi-label">Peak Aggregate</span>
          <span class="kpi-value">${bp ? fmt(bp.value, bp.unit === "tok/s" ? 1 : 1) + `<span class="kpi-unit">${esc(bp.unit)}</span>` : (bsp && bsp.plain_tps ? fmt(bsp.plain_tps, 1) + `<span class="kpi-unit">tok/s</span>` : "-")}</span>
          <span class="kpi-sub">${bp ? `c=${bp.streams} &middot; ${esc(bp.hw_short)}` : (bsp && bsp.plain_tps ? "undrafted baseline" : "single stream")}</span>
        </div>
        <div class="kpi-card">
          <span class="kpi-label">Speculative Gain</span>
          <span class="kpi-value" style="color:var(--c-draft)">${
            bsp && bsp.speedup ? fmt(bsp.speedup, 2) + `<span class="kpi-unit">x</span>`
            : bsp && bsp.tokens_a_round ? fmt(bsp.tokens_a_round, 2) + `<span class="kpi-unit">tok/rnd</span>`
            : "-"
          }</span>
          <span class="kpi-sub">${
            bsp && bsp.speedup ? `${fmt(bsp.drafted_tps, 1)} vs ${fmt(bsp.plain_tps, 1)} tok/s${bsp.parity_total ? ` &middot; ${bsp.parity_passed}/${bsp.parity_total} exact` : ""}`
            : bsp && bsp.tokens_a_round ? `${bsp.accept_rate ? Math.round(bsp.accept_rate * 100) + "% accept · " : ""}${esc(bsp.hw_short)}`
            : "no speculative measurement"
          }</span>
        </div>
        <div class="kpi-card">
          <span class="kpi-label">${bl ? "10-Q Logic Gate" : "Composite Quality"}</span>
          <span class="kpi-value" style="color:var(--c-pass)">${
            bl && bl.think_n ? `${bl.think_right}/${bl.think_n}<span class="kpi-unit">${Math.round(100 * bl.think_right / bl.think_n)}%</span>`
            : bq && bq.composite !== null ? fmt(bq.composite, 1) + `<span class="kpi-unit">%</span>`
            : "-"
          }</span>
          <span class="kpi-sub">${
            bl && bl.off_n && bl.think_n ? `off ${bl.off_right}/${bl.off_n} &rarr; think ${bl.think_right}/${bl.think_n}`
            : bq ? `across ${bq.composite_n} core suites`
            : "no logic / suite run yet"
          }</span>
        </div>
        <div class="kpi-card">
          <span class="kpi-label">Weight Size &amp; Disk Storage</span>
          <span class="kpi-value">${esc(mWtRange)}</span>
          <span class="kpi-sub">${mDiskRange !== "-" ? `disk ${esc(mDiskRange)}` : "no local storage"}${mw.params ? ` &middot; ${esc(mw.params)}` : ""}${mTypes.length ? ` &middot; ${mTypes.length} ${mTypes.length === 1 ? "type" : "types"}` : ""}</span>
        </div>
        <div class="kpi-card">
          <span class="kpi-label">Tested Configurations</span>
          <span class="kpi-value">${mod.target_count}<span class="kpi-unit">${mod.target_count === 1 ? "config" : "configs"}</span></span>
          <span class="kpi-sub">${mod.hardware.length} ${mod.hardware.length === 1 ? "platform" : "platforms"}${mod.recipes.length ? ` &middot; ${mod.recipes.length} ${mod.recipes.length === 1 ? "recipe" : "recipes"}` : ""}</span>
        </div>
        <div class="kpi-card">
          <span class="kpi-label">Total Ledger Runs</span>
          <span class="kpi-value">${mod.runs_count}<span class="kpi-unit">runs</span></span>
          <span class="kpi-sub">${esc(mod.first_date)} to ${esc(mod.last_date)}</span>
        </div>
      </section>

      <section class="card">
        <div class="card-header">
          <div>
            <h3 class="card-title">Tested Configurations &amp; Hardware Variants (${members.length})</h3>
            <p class="card-sub">Every quantization, drafter, and hardware configuration measured for ${esc(mod.name)}. Click any row to open its full target dossier.</p>
          </div>
        </div>
        <div class="table-wrap">
          <table class="data-table">
            <thead>
              <tr>
                <th>Configuration &amp; Target</th>
                <th>Type</th>
                <th class="num">Weights</th>
                <th class="num">Disk</th>
                <th>Hardware</th>
                <th class="num">1-Stream</th>
                <th class="num">Speculative</th>
                <th>Logic / Quality / Vision</th>
                <th class="num">Runs</th>
                <th class="num">Measured</th>
                <th class="num">Inspect</th>
              </tr>
            </thead>
            <tbody>
              ${members.map((t) => {
                const hs = targetHeadlineSpeed(t);
                const specPill = t.speculative && t.speculative.speedup
                  ? `<span class="pill pill-draft">${fmt(t.speculative.speedup, 2)}x</span>`
                  : t.rounds_c1 && t.rounds_c1.tokens_a_round
                  ? `<span class="pill pill-draft">${fmt(t.rounds_c1.tokens_a_round, 2)}/rnd</span>`
                  : `<span class="delta-neu">-</span>`;
                const qp = [];
                if (t.logic && (t.logic.off || t.logic.thinking)) {
                  const lo = t.logic.off;
                  const lt = t.logic.thinking;
                  const txt = lo && lt ? `logic ${lo.right}/${lo.n} -> ${lt.right}/${lt.n}` : lt ? `logic ${lt.right}/${lt.n}` : `logic ${lo.right}/${lo.n}`;
                  qp.push(`<span class="pill ${(lt || lo).right === (lt || lo).n ? "pill-pass" : "pill-warn"}">${esc(txt)}</span>`);
                }
                if (t.vision) {
                  if (t.vision.skipped) qp.push(`<span class="pill">vis: text-only</span>`);
                  else if (t.vision.n) qp.push(`<span class="pill ${t.vision.right === t.vision.n ? "pill-pass" : "pill-fail"}">vis ${t.vision.right}/${t.vision.n}</span>`);
                }
                if (t.composite_quality !== null) {
                  qp.push(`<span class="pill pill-pass">avg ${fmt(t.composite_quality, 1)}%</span>`);
                }
                if (t.modality === "speech" && t.speech) {
                  qp.push(`<span class="pill pill-pass">${t.speech.plans_passed}/${t.speech.plans_total} speech</span>`);
                }
                if (t.modality === "ocr" && t.ocr && t.ocr.sim_min) {
                  qp.push(`<span class="pill pill-pass">sim ${t.ocr.sim_min.toFixed(3)}-${t.ocr.sim_max.toFixed(3)}</span>`);
                }
                if (t.modality === "video" && t.videos) {
                  qp.push(`<span class="pill ${t.videos.ok ? "pill-pass" : "pill-fail"}">${t.videos.cases_passed}/${t.videos.cases_total} videos</span>`);
                  if (t.videos.gallery_count) qp.push(`<span class="pill pill-info">${t.videos.gallery_count} clips</span>`);
                }
                if (t.modality === "image" && t.images) {
                  qp.push(`<span class="pill ${t.images.ok ? "pill-pass" : "pill-fail"}">${t.images.cases_passed}/${t.images.cases_total} images</span>`);
                  if (t.images.gallery_count) qp.push(`<span class="pill pill-info">${t.images.gallery_count} refs</span>`);
                  if (t.images.edit_supported) qp.push(`<span class="pill pill-draft">edits</span>`);
                }
                const tGames = getTargetGames(t);
                if (tGames.length) {
                  const gOk = tGames.some((gm) => gm && gm.ok);
                  qp.push(`<span class="pill ${gOk ? "pill-pass" : "pill-warn"}">Torchlight ${gOk ? "PASS" : "Live"}</span>`);
                }
                const tShaders = getTargetGpuShaders(t);
                if (tShaders.length) {
                  const sOk = tShaders.filter((dm) => dm && dm.ok).length;
                  qp.push(`<span class="pill ${sOk === tShaders.length ? "pill-pass" : "pill-warn"}">${sOk}/${tShaders.length} gpu demos</span>`);
                }
                return `<tr class="row-clickable" data-go="${esc(t.target)}">
                  <td style="max-width:270px">
                    <div class="model-cell">
                      <span class="model-cell-title" style="white-space:normal">${esc(t.model_name)}</span>
                      <span class="model-cell-id">${esc(t.target)} ${t.experimental ? `<span class="pill pill-warn">exp</span>` : ""}</span>
                    </div>
                  </td>
                  <td>${wtBadge(t.weights)}</td>
                  <td class="num">${wtSizeCell(t.weights)}</td>
                  <td class="num">${diskSizeCell(t.weights)}</td>
                  <td>${hwBadge(t)}</td>
                  <td class="num" style="font-weight:700">${hs ? `${fmt(hs.value, t.modality === "ocr" ? 0 : 1)} <span style="font-size:11px;color:var(--ink-muted)">${esc(hs.unit)}</span>` : "-"}</td>
                  <td class="num">${specPill}</td>
                  <td><div class="suite-pills">${qp.join("") || `<span class="delta-neu">-</span>`}</div></td>
                  <td class="num">${t.runs_count}</td>
                  <td class="num" style="color:var(--ink-muted)">${esc(t.last_date)}</td>
                  <td class="num" onclick="event.stopPropagation()">
                    <div style="display:inline-flex;gap:5px;align-items:center">
                      ${recipeBtn(t.recipe_url, t.recipe_repo, "Recipe")}
                      ${t.has_logic_transcripts ? `<a class="btn btn-sm" style="padding:3px 8px;font-size:11px" href="#/logic/${encodeURIComponent(t.target)}">CoT</a>` : ""}
                      <a class="btn btn-sm" style="padding:3px 8px;font-size:11px" href="#/target/${encodeURIComponent(t.target)}">Dossier</a>
                    </div>
                  </td>
                </tr>`;
              }).join("")}
            </tbody>
          </table>
        </div>
      </section>

      ${variantBars.length >= 2 ? `
        <section class="card">
          <div class="card-header">
            <div>
              <h3 class="card-title">Speed Comparison Across ${esc(mod.name)} Configurations</h3>
              <p class="card-sub">1-stream headline throughput across every tested quantization, drafter, and machine. Click any bar to open that configuration's dossier.</p>
            </div>
          </div>
          <div class="chart-box" id="model-variant-bars"></div>
        </section>
      ` : ""}

      ${trendTarget ? `
        <section class="card">
          <div class="card-header">
            <div>
              <h3 class="card-title">Longitudinal Performance Trend (${esc(trendTarget.target)})</h3>
              <p class="card-sub">${trendTarget.trend.length} chronological runs tracked for ${esc(trendTarget.model_name)}. Hover any point for run ID, plan, and engine commit.</p>
            </div>
            <a class="btn btn-sm" href="#/target/${encodeURIComponent(trendTarget.target)}">Open Dossier &rarr;</a>
          </div>
          <div class="chart-box" id="model-trend-chart"></div>
        </section>
      ` : ""}

      ${specTarget && specTarget.speculative ? (() => {
        const sp = specTarget.speculative;
        const phases = Object.keys(sp.by_phase || {});
        return `<section class="card">
          <div class="card-header">
            <div>
              <h3 class="card-title">Speculative Decoding Breakdown (${esc(specTarget.target)})</h3>
              <p class="card-sub">Drafted vs undrafted (<code>draft=false</code>) 256-token greedy decode throughput and bit-for-bit greedy parity.</p>
            </div>
            <div style="display:flex;gap:8px;flex-wrap:wrap;align-items:center">
              ${sp.speedup ? `<span class="pill pill-draft">${fmt(sp.speedup, 2)}x speedup</span>` : ""}
              ${sp.drafted_tps ? `<span class="pill pill-info">${fmt(sp.drafted_tps, 1)} vs ${fmt(sp.plain_tps, 1)} tok/s</span>` : ""}
              ${sp.parity_total ? `<span class="pill ${sp.parity_passed === sp.parity_total ? "pill-pass" : "pill-fail"}">parity ${sp.parity_passed}/${sp.parity_total}</span>` : ""}
            </div>
          </div>
          ${phases.length ? `<div class="table-wrap"><table class="data-table">
            <thead>
              <tr>
                <th>Domain</th>
                <th class="num">Drafted (tok/s)</th>
                <th class="num">Undrafted (tok/s)</th>
                <th class="num">Speedup</th>
                <th class="num">Drafted TTFT</th>
                <th>Greedy Parity</th>
                <th>SHA</th>
              </tr>
            </thead>
            <tbody>
              ${phases.map((ph) => {
                const c = sp.by_phase[ph] || {};
                return `<tr>
                  <td class="mono" style="font-weight:600">${esc(ph)}</td>
                  <td class="num" style="font-weight:700;color:var(--accent)">${c.drafted_tps !== null && c.drafted_tps !== undefined ? fmt(c.drafted_tps, 1) : "-"}</td>
                  <td class="num">${c.plain_tps !== null && c.plain_tps !== undefined ? fmt(c.plain_tps, 1) : "-"}</td>
                  <td class="num" style="font-weight:600;color:var(--c-draft)">${c.speedup ? fmt(c.speedup, 2) + "x" : "-"}</td>
                  <td class="num">${c.drafted_ttft !== null && c.drafted_ttft !== undefined ? fmt(c.drafted_ttft, 2) + " s" : "-"}</td>
                  <td>${c.exact === true ? `<span class="pill pill-pass">EXACT</span>` : c.exact === false ? `<span class="pill pill-fail">DIFF</span>` : `<span class="pill">n/a</span>`}</td>
                  <td class="mono" style="font-size:11.5px;color:var(--ink-muted)">${esc(c.drafted_sha || "")}</td>
                </tr>`;
              }).join("")}
            </tbody>
          </table></div>` : ""}
        </section>`;
      })() : ""}

      ${logicTarget && logicTarget.logic ? (() => {
        const lo = logicTarget.logic.off;
        const lt = logicTarget.logic.thinking;
        const qids = Array.from(new Set([
          ...Object.keys((lo && lo.per_question) || {}),
          ...Object.keys((lt && lt.per_question) || {}),
        ]));
        return `<section class="card">
          <div class="card-header">
            <div>
              <h3 class="card-title">10-Question Logic Gate (${esc(logicTarget.target)})</h3>
              <p class="card-sub">Thinking Off vs Thinking On accuracy and speed. Click any question pill to inspect full Before/After replies and Chain of Thought.</p>
            </div>
            <div style="display:flex;gap:8px;flex-wrap:wrap;align-items:center">
              ${lo ? `<span class="pill ${lo.right === lo.n ? "pill-pass" : "pill-warn"}">Off: ${lo.right}/${lo.n} (${fmt(logicTps(lo), 1)} tok/s)</span>` : ""}
              ${lt ? `<span class="pill ${lt.right === lt.n ? "pill-pass" : "pill-warn"}">Thinking: ${lt.right}/${lt.n} (${fmt(logicTps(lt), 1)} tok/s)</span>` : ""}
              ${logicTarget.has_logic_transcripts ? `<a class="btn btn-sm btn-primary" href="#/logic/${encodeURIComponent(logicTarget.target)}">Before / After + CoT</a>` : ""}
            </div>
          </div>
          ${qids.length ? `<div style="display:flex;flex-wrap:wrap;gap:6px">
            ${qids.map((qid) => {
              const po = lo && lo.per_question ? lo.per_question[qid] : null;
              const pt = lt && lt.per_question ? lt.per_question[qid] : null;
              const ok = pt !== null ? pt : po;
              const fixed = po === false && pt === true;
              const tag = (po !== null && pt !== null) ? `off:${po ? "ok" : "x"} / think:${pt ? "ok" : "x"}` : (ok ? "PASS" : "FAIL");
              return `<a class="pill pill-link ${fixed ? "pill-draft" : (ok ? "pill-pass" : "pill-fail")}" href="#/logic/${encodeURIComponent(logicTarget.target)}/${encodeURIComponent(qid)}">${esc(qid)}: ${tag}</a>`;
            }).join("")}
          </div>` : ""}
        </section>`;
      })() : ""}

      ${visTarget && visTarget.vision ? (() => {
        const v = visTarget.vision;
        const cases = v.cases || [];
        return `<section class="card">
          <div class="card-header">
            <div>
              <h3 class="card-title">Built-in Offline Vision Check (${esc(visTarget.target)})</h3>
              <p class="card-sub">6 synthetic PNG multimodal checks (color/shape, OCR, counting, spatial layout, 2-image arithmetic, bar chart).</p>
            </div>
            <div style="display:flex;gap:8px;flex-wrap:wrap;align-items:center">
              ${v.skipped
                ? `<span class="pill">Skipped: ${esc(v.reason || "text-only")}</span>`
                : `<span class="pill ${v.right === v.n ? "pill-pass" : "pill-fail"}">${v.right}/${v.n} (${fmt(v.pct, 1)}%)</span>
                   ${v.avg_tps ? `<span class="pill pill-info">${fmt(v.avg_tps, 1)} tok/s</span>` : ""}`}
            </div>
          </div>
          ${cases.length ? `<div style="display:flex;flex-wrap:wrap;gap:6px">
            ${cases.map((c) => `<span class="pill ${c.ok ? "pill-pass" : "pill-fail"}">${esc(c.id)}: ${c.ok ? "PASS" : "FAIL"} (${esc(c.got)})</span>`).join("")}
          </div>` : ""}
        </section>`;
      })() : ""}

      ${(() => {
        const vidTargets = members.filter((m) => m.videos && m.videos.cases);
        const imgTargets = members.filter((m) => m.images && m.images.cases);
        const gmTargets = members.filter((m) => getTargetGames(m).length > 0);
        const dmTargets = members.filter((m) => getTargetGpuShaders(m).length > 0);
        const vxTargets = members.filter((m) => getTargetVoxels(m).length > 0);
        return (
          vidTargets.map((vt) => renderVideoGalleryCard(vt, `${vt.model_name || vt.target} (${vt.hw_short || ""})`)).join("") +
          imgTargets.map((it) => renderImageGalleryCard(it, it.model_name || it.target)).join("") +
          (gmTargets.length ? `<div id="model-torchlight-section">${gmTargets.map((gt) => renderGameDemoCard(gt, gt.model_name || gt.target)).join("")}</div>` : "") +
          dmTargets.map((dt) => renderGpuDemoCard(dt, dt.model_name || dt.target)).join("") +
          vxTargets.map((vt) => renderVoxelCard(vt, vt.model_name || vt.target)).join("")
        );
      })()}

      ${singleTarget && singleRuns.length ? `
        <section class="card">
          <div class="card-header">
            <div>
              <h3 class="card-title">Recorded Runs (${singleRuns.length})</h3>
              <p class="card-sub">Newest first. Click any run to view checks, or open the full target dossier for complete logs and raw artifacts.</p>
            </div>
            <a class="btn btn-sm" href="#/target/${encodeURIComponent(singleTarget.target)}">Full Dossier &rarr;</a>
          </div>
          <div class="table-wrap">
            <table class="data-table">
              <thead>
                <tr>
                  <th class="num">Measured</th>
                  <th>Run ID</th>
                  <th>Plan / Status</th>
                  <th>Summary</th>
                  <th class="num">Inspect</th>
                </tr>
              </thead>
              <tbody>
                ${singleRuns.map((r) => {
                  const stCls = r.status === "done" || r.status === "published" ? "pill-pass" : (r.status || "").startsWith("abort") ? "pill-fail" : "pill-warn";
                  const bits = [];
                  if (r.logic && (r.logic["logic-off"] || r.logic["logic-thinking"])) {
                    const lo = r.logic["logic-off"];
                    const lt = r.logic["logic-thinking"];
                    if (lo && lt) bits.push(`<span class="pill ${lt.right === lt.n ? "pill-pass" : "pill-warn"}">logic ${lo.right}/${lo.n} -> ${lt.right}/${lt.n}</span>`);
                    else {
                      const m1 = lt || lo;
                      bits.push(`<span class="pill ${m1.right === m1.n ? "pill-pass" : "pill-warn"}">logic ${m1.right}/${m1.n}</span>`);
                    }
                  }
                  if (r.speculative && r.speculative.speedup) {
                    bits.push(`<span class="pill pill-draft">spec ${fmt(r.speculative.speedup, 2)}x (${fmt(r.speculative.drafted_tps, 1)} tok/s)</span>`);
                  }
                  if (Array.isArray(r.gpu_demos) && r.gpu_demos.length) {
                    const rGm = r.gpu_demos.filter((dm) => isGameEntry(dm));
                    const rSh = r.gpu_demos.filter((dm) => !isGameEntry(dm));
                    if (rGm.length) {
                      const gOk = rGm.some((dm) => dm.ok);
                      bits.push(`<span class="pill ${gOk ? "pill-pass" : "pill-warn"}">Torchlight ${gOk ? "PASS" : "Live"}</span>`);
                    }
                    if (rSh.length) {
                      const sOk = rSh.filter((dm) => dm.ok).length;
                      bits.push(`<span class="pill ${sOk === rSh.length ? "pill-pass" : "pill-warn"}">${sOk}/${rSh.length} gpu demos</span>`);
                    }
                  }
                  const runHref = `#/target/${encodeURIComponent(singleTarget.target)}/${r.run}`;
                  const runClean = `target/${singleTarget.target}/${r.run}/`;
                  return `<tr class="row-clickable" data-nav="${esc(runHref)}">
                    <td class="num mono" style="white-space:nowrap">${esc(r.started || "")}</td>
                    <td class="mono" style="font-size:12px">${esc(r.run)}</td>
                    <td><span class="pill">${esc(r.plan || "run")}</span> <span class="pill ${stCls}">${esc(r.status || "done")}</span></td>
                    <td><div class="suite-pills">${bits.join("") || `<span class="pill">${Object.keys(r.checks || {}).length} checks</span>`}</div></td>
                    <td class="num" onclick="event.stopPropagation()">
                      <button type="button" class="icon-copy-btn" data-copy-link="${esc(runClean)}">${LINK_SVG} Link</button>
                    </td>
                  </tr>`;
                }).join("")}
              </tbody>
            </table>
          </div>
        </section>
      ` : ""}
    </div>`;

    app.querySelectorAll("[data-go]").forEach((el) => {
      if (!el.dataset.go) return;
      el.addEventListener("click", () => openTarget(el.dataset.go));
    });
    app.querySelectorAll("[data-nav]").forEach((el) => {
      if (!el.dataset.nav) return;
      el.addEventListener("click", () => navigate(el.dataset.nav));
    });
    bindCopyButtons(app);
    bindImageGallery(app);

    if (variantBars.length >= 2) {
      C.horizontalBars(document.getElementById("model-variant-bars"), variantBars, {
        labelW: 255,
        rightW: 165,
        rowH: 30,
        width: 960,
        onSelect: (row) => openTarget(row.target),
        ariaLabel: `${mod.name} configuration speed comparison`,
      });
    }
    if (trendTarget) {
      C.targetTrend(document.getElementById("model-trend-chart"), trendTarget.trend, { color: C.hwColor(trendTarget.hw_key) });
    }
  }

  /* ==========================================================================
     Unified Recipe Catalog & Full Recipe Documentation View
     ========================================================================== */

  function _resolveRepoUrl(href, owner, slug, branch, isImg, ctx) {
    if (!href) return "#";
    const s = href.trim();
    const isMirrored = Boolean(ctx && ctx.mirrored);
    const ownerLow = (owner || "cantkow").toLowerCase();

    // Rewrite same-site recipes.c21r.com links and old GitHub Pages telemetry links to local SPA routes
    const siteM = s.match(/^https?:\/\/recipes\.c21r\.com\/?(.*)$/i);
    if (siteM) {
      const rest = (siteM[1] || "").replace(/^\/+/, "");
      if (!rest) return routeUrl("overview");
      if (/^(raw|archives|git|voxel|demos|images|videos|audio|data|og)\//i.test(rest)) {
        return assetUrl(rest);
      }
      return routeUrl(rest);
    }
    const ghpM = s.match(/^https?:\/\/bobclawblaw\.github\.io\/recipe-harness\/?(.*)$/i);
    if (ghpM) {
      const rest = (ghpM[1] || "").replace(/^\/+|\/+$/g, "");
      return rest ? routeUrl(rest) : routeUrl("overview");
    }

    // Rewrite raw.githubusercontent.com/<owner>/<repo>/<branch>/<path> to local mirror raw files
    const rawM = s.match(/^https?:\/\/raw\.githubusercontent\.com\/([^/]+)\/([^/]+)\/[^/]+\/(.+)$/i);
    if (rawM && rawM[1].toLowerCase() === ownerLow) {
      const targetRec = state.recipesBySlug && state.recipesBySlug[rawM[2].toLowerCase()];
      if (targetRec && targetRec.mirrored) {
        return assetUrl(`raw/${encodeURIComponent(targetRec.slug)}/${encodePathSegments(rawM[3])}`);
      }
      if (isMirrored && rawM[2].toLowerCase() === slug.toLowerCase()) {
        return assetUrl(`raw/${encodeURIComponent(slug)}/${encodePathSegments(rawM[3])}`);
      }
    }

    // Rewrite github.com/<owner>/<repo> links to local mirror pages/files when mirrored
    const ghM = s.match(/^https?:\/\/github\.com\/([^/]+)\/([^/#?]+)(?:\/(blob|tree|raw)\/[^/]+(?:\/([^#?]+))?)?(?:[?#].*)?$/i);
    if (ghM && ghM[1].toLowerCase() === ownerLow) {
      const repoName = ghM[2].replace(/\.git$/i, "");
      const repoLow = repoName.toLowerCase();
      const mode = (ghM[3] || "").toLowerCase();
      const subPath = (ghM[4] || "").replace(/^\/+|\/+$/g, "");
      if (repoLow === "tensorfold") {
        return routeUrl("recipes?mirror=tensorfold");
      }
      if (repoLow === "recipe-harness") {
        if (subPath === "STATS.md" && mirrorEnabled()) return assetUrl("raw/recipe-harness/STATS.md");
        if (subPath === "STATS.pdf" && mirrorEnabled()) return assetUrl("raw/recipe-harness/STATS.pdf");
        return routeUrl("overview");
      }
      const targetRec = state.recipesBySlug && state.recipesBySlug[repoLow];
      if (targetRec) {
        if (mode === "blob" && subPath && Array.isArray(targetRec.docs)) {
          const matchedDoc = targetRec.docs.find((d) => (d.path || "").toLowerCase() === subPath.toLowerCase());
          if (matchedDoc && matchedDoc.slug) {
            return routeUrl(`recipe/${encodeURIComponent(targetRec.slug)}/${encodeURIComponent(matchedDoc.slug)}`);
          }
        }
        if (mode === "raw" && subPath && targetRec.mirrored) {
          return assetUrl(`raw/${encodeURIComponent(targetRec.slug)}/${encodePathSegments(subPath)}`);
        }
        if (mode === "blob" && subPath && targetRec.mirrored) {
          if (isImg) return assetUrl(`raw/${encodeURIComponent(targetRec.slug)}/${encodePathSegments(subPath)}`);
          return routeUrl(`recipe/${encodeURIComponent(targetRec.slug)}?tab=files&file=${encodeURIComponent(subPath)}`);
        }
        if (mode === "tree" && subPath && targetRec.mirrored) {
          return routeUrl(`recipe/${encodeURIComponent(targetRec.slug)}?tab=files&dir=${encodeURIComponent(subPath)}`);
        }
        return routeUrl(`recipe/${encodeURIComponent(targetRec.slug)}`);
      }
    }

    if (/^(https?:|mailto:|#)/i.test(s)) return s;

    const clean = s.split("#")[0].split("?")[0].replace(/^\.\//, "").replace(/^\/+/, "");
    if (!isImg && clean && ctx && ctx.docsByPath) {
      const pubDoc = ctx.docsByPath[clean.toLowerCase()];
      if (pubDoc && pubDoc.slug) {
        return routeUrl(`recipe/${encodeURIComponent(slug)}/${encodeURIComponent(pubDoc.slug)}`);
      }
    }
    if (isMirrored && clean) {
      if (isImg) {
        return assetUrl(`raw/${encodeURIComponent(slug)}/${encodePathSegments(clean)}`);
      }
      if (ctx.filesByPath && ctx.filesByPath[clean]) {
        const meta = ctx.filesByPath[clean];
        if (meta.kind === "image" || meta.kind === "audio" || meta.kind === "pdf") {
          return assetUrl(`raw/${encodeURIComponent(slug)}/${encodePathSegments(clean)}`);
        }
        return routeUrl(`recipe/${encodeURIComponent(slug)}?tab=files&file=${encodeURIComponent(clean)}`);
      }
      if (ctx.dirs && ctx.dirs.has(clean.replace(/\/+$/, ""))) {
        return routeUrl(`recipe/${encodeURIComponent(slug)}?tab=files&dir=${encodeURIComponent(clean.replace(/\/+$/, ""))}`);
      }
      return assetUrl(`raw/${encodeURIComponent(slug)}/${encodePathSegments(clean)}`);
    }
    if (isImg) {
      return `https://raw.githubusercontent.com/${owner}/${slug}/${branch || "main"}/${clean}`;
    }
    return `https://github.com/${owner}/${slug}/blob/${branch || "main"}/${clean}`;
  }

  function _mdInline(raw, owner, slug, branch, ctx) {
    // Protect inline code spans first
    const codes = [];
    let s = raw.replace(/`([^`]+)`/g, (_, c) => {
      codes.push(`<code>${esc(c)}</code>`);
      return `\u0000C${codes.length - 1}\u0000`;
    });
    // Preserve raw inline HTML <img> tags safely by extracting them before escaping
    const imgs = [];
    s = s.replace(/<img\s+([^>]*?)\/?>/gi, (_, attrs) => {
      const srcM = attrs.match(/src=["']([^"']+)["']/i);
      const altM = attrs.match(/alt=["']([^"']*)["']/i);
      const wM = attrs.match(/width=["']?(\d+%?)["']?/i);
      if (!srcM) return "";
      const iUrl = _resolveRepoUrl(srcM[1], owner, slug, branch, true, ctx);
      const wAttr = wM ? ` style="max-width:${esc(wM[1])}${/^\d+$/.test(wM[1]) ? "px" : ""}"` : "";
      imgs.push(`<img src="${esc(iUrl)}" alt="${esc(altM ? altM[1] : "")}" loading="lazy"${wAttr}>`);
      return `\u0000I${imgs.length - 1}\u0000`;
    });
    // Escape HTML (unescape &amp; back to & when extracting link/image URLs so esc() does not double-escape query params)
    s = esc(s);
    const unamp = (u) => u.replace(/&amp;/g, "&");
    // Linked badge images: [![alt](img)](href)
    s = s.replace(/\[!\[([^\]]*)\]\(([^)]+)\)\]\(([^)]+)\)/g, (_, alt, img, href) => {
      const iUrl = _resolveRepoUrl(unamp(img), owner, slug, branch, true, ctx);
      const hUrl = _resolveRepoUrl(unamp(href), owner, slug, branch, false, ctx);
      const isInternal = hUrl.startsWith("#") || hUrl.startsWith(SITE_ROOT);
      const isRawAsset = /(^|\/)(raw|archives|git)\//i.test(hUrl);
      const targetAttr = isInternal && !isRawAsset ? "" : ' target="_blank" rel="noopener"';
      return `<a href="${esc(hUrl)}"${targetAttr}><img src="${esc(iUrl)}" alt="${esc(alt)}" loading="lazy"></a>`;
    });
    // Standalone images: ![alt](img)
    s = s.replace(/!\[([^\]]*)\]\(([^)]+)\)/g, (_, alt, img) => {
      const iUrl = _resolveRepoUrl(unamp(img), owner, slug, branch, true, ctx);
      return `<img src="${esc(iUrl)}" alt="${esc(alt)}" loading="lazy">`;
    });
    // Links: [text](href)
    s = s.replace(/\[([^\]]+)\]\(([^)]+)\)/g, (_, txt, href) => {
      const hUrl = _resolveRepoUrl(unamp(href), owner, slug, branch, false, ctx);
      const isInternal = hUrl.startsWith("#") || hUrl.startsWith(SITE_ROOT);
      const isRawAsset = /(^|\/)(raw|archives|git)\//i.test(hUrl);
      const targetAttr = isInternal && !isRawAsset ? "" : ' target="_blank" rel="noopener"';
      return `<a href="${esc(hUrl)}"${targetAttr}>${txt}</a>`;
    });
    // Bold & italic
    s = s.replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>");
    s = s.replace(/__([^_]+)__/g, "<strong>$1</strong>");
    s = s.replace(/(^|[\s(])\*([^*]+)\*(?=[\s).,;:!?]|$)/g, "$1<em>$2</em>");
    // Restore inline images & code
    s = s.replace(/\u0000I(\d+)\u0000/g, (_, idx) => imgs[Number(idx)] || "");
    s = s.replace(/\u0000C(\d+)\u0000/g, (_, idx) => codes[Number(idx)] || "");
    return s;
  }

  function renderMarkdown(md, owner, slug, branch, ctx) {
    if (!md || !md.trim()) {
      return `<p style="color:var(--ink-muted)">No README.md content bundled for this recipe yet.</p>`;
    }
    const lines = md.replace(/\r\n/g, "\n").split("\n");
    const out = [];
    let i = 0;

    while (i < lines.length) {
      const line = lines[i];
      const trim = line.trim();

      // Skip bare layout wrapper tags
      if (/^<\/?(div|center|p)(\s[^>]*)?>$/i.test(trim) || /^<!--.*-->$/.test(trim)) {
        i += 1;
        continue;
      }

      // Details / summary blocks
      if (/^<details>/i.test(trim)) {
        out.push("<details>");
        i += 1;
        continue;
      }
      if (/^<\/details>/i.test(trim)) {
        out.push("</details>");
        i += 1;
        continue;
      }
      const sumM = trim.match(/^<summary>(.*)<\/summary>$/i);
      if (sumM) {
        const cleanSum = sumM[1].replace(/<\/?strong>/gi, "");
        out.push(`<summary>${esc(cleanSum)}</summary>`);
        i += 1;
        continue;
      }

      if (!trim) {
        i += 1;
        continue;
      }

      // Fenced code blocks
      const fenceM = trim.match(/^(`{3,}|~{3,})\s*([a-zA-Z0-9_+-]*)/);
      if (fenceM) {
        const fence = fenceM[1][0].repeat(fenceM[1].length);
        const lang = fenceM[2] || "text";
        const buf = [];
        i += 1;
        while (i < lines.length && !lines[i].trim().startsWith(fence)) {
          buf.push(lines[i]);
          i += 1;
        }
        i += 1;
        const codeText = buf.join("\n");
        out.push(
          `<div class="md-code-wrap">` +
            `<div class="md-code-head"><span>${esc(lang)}</span><button type="button" class="btn btn-ghost btn-sm" data-copy-raw="${esc(codeText)}">Copy</button></div>` +
            `<pre><code>${esc(codeText)}</code></pre>` +
          `</div>`
        );
        continue;
      }

      // Horizontal rule
      if (/^(-{3,}|\*{3,}|_{3,})$/.test(trim)) {
        out.push("<hr>");
        i += 1;
        continue;
      }

      // Headings
      const hM = trim.match(/^(#{1,4})\s+(.+?)\s*#*$/);
      if (hM) {
        const lvl = hM[1].length;
        const hid = hM[2].toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "");
        out.push(`<h${lvl} id="${esc(hid)}">${_mdInline(hM[2], owner, slug, branch, ctx)}</h${lvl}>`);
        i += 1;
        continue;
      }

      // Blockquotes & GitHub Alerts
      if (trim.startsWith(">")) {
        const bq = [];
        while (i < lines.length && lines[i].trim().startsWith(">")) {
          bq.push(lines[i].trim().replace(/^>\s?/, ""));
          i += 1;
        }
        let cls = "";
        if (bq.length && /^\[!(IMPORTANT|NOTE|TIP|WARNING|CAUTION)\]/i.test(bq[0])) {
          const kind = bq[0].match(/^\[!([A-Z]+)\]/i)[1].toLowerCase();
          cls = ` class="md-alert-${kind}"`;
          bq[0] = `**${kind.toUpperCase()}** ` + bq[0].replace(/^\[![A-Z]+\]\s*/i, "");
        }
        out.push(`<blockquote${cls}>${bq.filter(Boolean).map((l) => `<p>${_mdInline(l, owner, slug, branch, ctx)}</p>`).join("")}</blockquote>`);
        continue;
      }

      // GFM Tables
      if (trim.includes("|") && i + 1 < lines.length && /^\s*\|?[\s:-]+\|[\s|:-]*$/.test(lines[i + 1])) {
        const splitRow = (r) => r.trim().replace(/^\||\|$/g, "").split("|").map((c) => c.trim());
        const headers = splitRow(line);
        i += 2;
        const rows = [];
        while (i < lines.length && lines[i].trim().includes("|") && lines[i].trim()) {
          rows.push(splitRow(lines[i]));
          i += 1;
        }
        const th = headers.map((h) => `<th>${_mdInline(h, owner, slug, branch, ctx)}</th>`).join("");
        const tb = rows
          .map((r) => `<tr>${headers.map((_, ci) => `<td>${_mdInline(r[ci] || "", owner, slug, branch, ctx)}</td>`).join("")}</tr>`)
          .join("");
        out.push(`<div class="md-table-wrap"><table><thead><tr>${th}</tr></thead><tbody>${tb}</tbody></table></div>`);
        continue;
      }

      // Unordered lists (joining wrapped indented continuation lines onto the active item)
      if (/^[-*+]\s+/.test(trim)) {
        const items = [];
        while (i < lines.length && /^[-*+]\s+/.test(lines[i].trim())) {
          const parts = [lines[i].trim().replace(/^[-*+]\s+/, "")];
          i += 1;
          while (
            i < lines.length &&
            /^\s{2,}\S/.test(lines[i]) &&
            !/^[-*+]\s+|^\d+\.\s+|^(#{1,4}\s|`{3,}|~{3,}|>|-{3,}$)/.test(lines[i].trim())
          ) {
            parts.push(lines[i].trim());
            i += 1;
          }
          items.push(parts.join(" "));
        }
        out.push(`<ul>${items.map((it) => `<li>${_mdInline(it, owner, slug, branch, ctx)}</li>`).join("")}</ul>`);
        continue;
      }

      // Ordered lists (joining wrapped indented continuation lines onto the active item)
      if (/^\d+\.\s+/.test(trim)) {
        const items = [];
        while (i < lines.length && /^\d+\.\s+/.test(lines[i].trim())) {
          const parts = [lines[i].trim().replace(/^\d+\.\s+/, "")];
          i += 1;
          while (
            i < lines.length &&
            /^\s{2,}\S/.test(lines[i]) &&
            !/^[-*+]\s+|^\d+\.\s+|^(#{1,4}\s|`{3,}|~{3,}|>|-{3,}$)/.test(lines[i].trim())
          ) {
            parts.push(lines[i].trim());
            i += 1;
          }
          items.push(parts.join(" "));
        }
        out.push(`<ol>${items.map((it) => `<li>${_mdInline(it, owner, slug, branch, ctx)}</li>`).join("")}</ol>`);
        continue;
      }

      // Badge line cluster
      if (trim.startsWith("[![")) {
        const bLines = [];
        while (i < lines.length && lines[i].trim().startsWith("[![")) {
          bLines.push(lines[i].trim());
          i += 1;
        }
        out.push(`<div class="md-badges">${bLines.map((b) => _mdInline(b, owner, slug, branch, ctx)).join(" ")}</div>`);
        continue;
      }

      // Regular paragraph
      const pLines = [];
      while (
        i < lines.length &&
        lines[i].trim() &&
        !/^(#{1,4}\s|`{3,}|~{3,}|>|[-*+]\s|\d+\.\s|-{3,}$|<\/?(div|details|summary|center))/i.test(lines[i].trim())
      ) {
        if (lines[i].trim().includes("|") && i + 1 < lines.length && /^\s*\|?[\s:-]+\|[\s|:-]*$/.test(lines[i + 1])) break;
        pLines.push(lines[i].trim());
        i += 1;
      }
      if (pLines.length) {
        out.push(`<p>${_mdInline(pLines.join(" "), owner, slug, branch, ctx)}</p>`);
      } else {
        i += 1;
      }
    }
    return out.join("\n");
  }

  function bindRawCopyButtons(container) {
    if (!container) return;
    container.querySelectorAll("[data-copy-raw]").forEach((btn) => {
      if (btn.dataset.rawBound) return;
      btn.dataset.rawBound = "1";
      btn.addEventListener("click", (e) => {
        e.preventDefault();
        e.stopPropagation();
        copyText(btn.dataset.copyRaw, btn);
      });
    });
  }

  function cleanRecipeDesc(r) {
    const raw = String((r && r.description) || "").trim();
    const looksLikeLinkBar =
      raw.includes("Live Telemetry Dossier") ||
      raw.includes("Telemetry Dossier (") ||
      raw.includes("10-Question Logic Gate |") ||
      (raw.match(/\s\|\s/g) || []).length >= 2 ||
      /^[-*]\s+/.test(raw);
    if (raw && !looksLikeLinkBar) {
      return raw;
    }
    const parts = [];
    if (r.formats && r.formats.length) parts.push(r.formats.slice(0, 3).join(" / "));
    if (r.hardware && r.hardware.length) parts.push(`on ${r.hardware.slice(0, 2).join(" & ")}`);
    const suffix = r.runs_count ? ` (${r.runs_count} verified ${r.runs_count === 1 ? "run" : "runs"})` : "";
    if (parts.length) {
      return `Turnkey local serving recipe (${parts.join(" ")})${suffix}.`;
    }
    return "Turnkey local serving recipe with full documentation and verified telemetry.";
  }

  function renderRecipes(app, params) {
    const all = state.data.recipes || [];
    const totalRuns = all.reduce((s, r) => s + (r.runs_count || 0), 0);
    const totalFiles = all.reduce((s, r) => s + (r.files_count || 0), 0);
    const withReadme = all.filter((r) => r.has_readme).length;
    const mirroredCount = all.filter((r) => r.mirrored).length;
    const mirror = state.data.mirror || {};
    const focusMirror = params && params.get ? (params.get("mirror") || "").toLowerCase() : "";

    const hwSet = new Set();
    const fmtSet = new Set();
    all.forEach((r) => {
      (r.hardware || []).forEach((h) => hwSet.add(h));
      (r.formats || []).forEach((f) => fmtSet.add(f));
    });
    const hwOpts = ["all", ...Array.from(hwSet).sort()];
    const fmtOpts = ["all", ...Array.from(fmtSet).sort()];

    const mirrorBannerHtml = mirror.enabled
      ? `<section class="mirror-banner">
          <div class="mirror-banner-head">
            <div class="mirror-banner-title">
              <span class="pill pill-pass">LIVE MIRROR</span>
              <span>Cloudflare Full Git &amp; File Mirror (recipes.c21r.com)</span>
            </div>
            <span style="font-size:12px;color:var(--ink-muted)">Synced ${esc(mirror.updated_utc || state.data.generated_utc)}</span>
          </div>
          <p class="mirror-banner-desc">
            Every recipe repository (${mirroredCount} repos, ${totalFiles.toLocaleString()} browsable files) plus <code>TensorFold.git</code> are mirrored directly on Cloudflare.
            Run the one-time git redirect below so any existing <code>https://github.com/cantkow/...</code> clone command (including <code>python3 -m mac up</code>) clones cleanly from this mirror:
          </p>
          <div class="mirror-cmd-row">
            <code>${esc(mirror.instead_of_cmd || "")}</code>
            <div style="display:flex;gap:6px;flex-shrink:0">
              <button type="button" class="btn btn-primary btn-sm" data-copy-raw="${esc(mirror.instead_of_cmd || "")}">Copy Git Redirect</button>
              <button type="button" class="btn btn-subtle btn-sm" data-copy-raw="${esc(mirror.undo_instead_of_cmd || "")}" title="Copy command to revert back to GitHub later">Copy Undo</button>
            </div>
          </div>
          <div class="mirror-core-grid">
            ${
              mirror.tensorfold
                ? `<div class="mirror-core-card ${focusMirror === "tensorfold" ? "highlight" : ""}">
                    <div class="mirror-core-head">
                      <span class="mirror-core-name">cantkow/TensorFold.git</span>
                      <span class="pill pill-info">${mirror.tensorfold.branches_count} branches</span>
                    </div>
                    <div class="mirror-core-meta">Engine mirror (HEAD <code>${esc((mirror.tensorfold.head_sha || "").slice(0, 10))}</code>, ${esc(mirror.tensorfold.head_date || "")}). Required by <code>python3 -m mac up</code>.</div>
                    <div style="display:flex;gap:6px;flex-wrap:wrap;margin-top:auto">
                      <button type="button" class="btn btn-primary btn-sm" data-copy-raw="${esc(mirror.tensorfold.clone_cmd)}">Copy git clone</button>
                      <button type="button" class="btn btn-subtle btn-sm" data-copy-raw="${esc(mirror.tensorfold.git_url)}">Copy URL</button>
                    </div>
                  </div>`
                : ""
            }
            ${
              mirror.recipe_harness
                ? `<div class="mirror-core-card">
                    <div class="mirror-core-head">
                      <span class="mirror-core-name">cantkow/recipe-harness.git</span>
                      <span class="pill">Benchmark Suite</span>
                    </div>
                    <div class="mirror-core-meta">Full harness + ledger git mirror (HEAD <code>${esc((mirror.recipe_harness.head_sha || "").slice(0, 10))}</code>, ${esc(mirror.recipe_harness.head_date || "")}).</div>
                    <div style="display:flex;gap:6px;flex-wrap:wrap;margin-top:auto">
                      <button type="button" class="btn btn-subtle btn-sm" data-copy-raw="${esc(mirror.recipe_harness.clone_cmd)}">Copy git clone</button>
                      <a class="btn btn-subtle btn-sm" href="${esc(assetUrl("raw/recipe-harness/STATS.md"))}" target="_blank" rel="noopener">STATS.md</a>
                      <a class="btn btn-subtle btn-sm" href="${esc(assetUrl("raw/recipe-harness/STATS.pdf"))}" target="_blank" rel="noopener">STATS.pdf</a>
                    </div>
                  </div>`
                : ""
            }
          </div>
        </section>`
      : "";

    app.innerHTML = `<div class="view-enter">
      <section class="page-head">
        <div>
          <h1 class="page-title">Published Recipes</h1>
          <p class="page-sub">Turnkey serving recipes for Apple Silicon Metal, RTX 5090/4090, and 1x-4x DGX Spark: full docs, browsable source trees, downloadable archives, working git clones, and live verified benchmarks.</p>
        </div>
        <div class="page-actions">
          <button type="button" class="btn btn-subtle btn-sm copy-link-btn" data-copy-link="recipes/">${LINK_SVG} Copy Permalink</button>
        </div>
      </section>

      ${mirrorBannerHtml}

      <section class="kpi-grid kpi-grid-4">
        <div class="kpi-card">
          <span class="kpi-label">Published Recipes</span>
          <span class="kpi-value">${all.length}</span>
          <span class="kpi-sub">${withReadme} with full bundled README</span>
        </div>
        <div class="kpi-card">
          <span class="kpi-label">Mirrored Files</span>
          <span class="kpi-value" style="color:var(--c-m5)">${totalFiles.toLocaleString()}</span>
          <span class="kpi-sub">${mirroredCount} repos with git + archives</span>
        </div>
        <div class="kpi-card">
          <span class="kpi-label">Verified Runs</span>
          <span class="kpi-value" style="color:var(--c-5090)">${totalRuns.toLocaleString()}</span>
          <span class="kpi-sub">Linked directly to recipe pages</span>
        </div>
        <div class="kpi-card">
          <span class="kpi-label">Hardware Targets</span>
          <span class="kpi-value" style="color:var(--c-spark)">${hwSet.size}</span>
          <span class="kpi-sub">Apple Silicon &amp; NVIDIA CUDA</span>
        </div>
      </section>

      <section class="card" style="margin-bottom:20px;padding:16px 18px">
        <div style="display:flex;flex-wrap:wrap;gap:10px;align-items:center;justify-content:space-between">
          <input type="search" id="recipes-search" class="input" style="flex:1;min-width:220px" placeholder="Filter recipes by model, hardware, format, or repo..." value="${esc(state.recipesQuery)}">
          <div style="display:flex;flex-wrap:wrap;gap:8px;align-items:center">
            <select id="recipes-hw" class="select">${hwOpts.map((h) => `<option value="${esc(h)}" ${state.recipesHw === h ? "selected" : ""}>${h === "all" ? "All Hardware" : esc(h)}</option>`).join("")}</select>
            <select id="recipes-fmt" class="select">${fmtOpts.map((f) => `<option value="${esc(f)}" ${state.recipesFmt === f ? "selected" : ""}>${f === "all" ? "All Formats" : esc(f)}</option>`).join("")}</select>
            <select id="recipes-sort" class="select">
              <option value="recent" ${state.recipesSort === "recent" ? "selected" : ""}>Sort: Most Recent</option>
              <option value="runs" ${state.recipesSort === "runs" ? "selected" : ""}>Sort: Most Benchmarked</option>
              <option value="stars" ${state.recipesSort === "stars" ? "selected" : ""}>Sort: Most Stars</option>
              <option value="alpha" ${state.recipesSort === "alpha" ? "selected" : ""}>Sort: A-Z</option>
            </select>
          </div>
        </div>
        <div id="recipes-count-line" style="font-size:12.5px;color:var(--ink-muted);margin-top:9px"></div>
      </section>

      <section class="recipes-grid" id="recipes-grid-body"></section>
    </div>`;

    function drawRecipes() {
      const q = state.recipesQuery.trim().toLowerCase();
      let filtered = all.filter((r) => {
        if (state.recipesHw !== "all" && !(r.hardware || []).includes(state.recipesHw)) return false;
        if (state.recipesFmt !== "all" && !(r.formats || []).includes(state.recipesFmt)) return false;
        if (state.recipesModality !== "all" && r.primary_modality !== state.recipesModality) return false;
        if (q) {
          const hay = [r.slug, r.title, r.repo, r.description, r.engine, ...(r.hardware || []), ...(r.formats || []), ...(r.topics || [])]
            .join(" ")
            .toLowerCase();
          if (!hay.includes(q)) return false;
        }
        return true;
      });

      filtered = [...filtered].sort((a, b) => {
        if (state.recipesSort === "stars") return (b.stars || 0) - (a.stars || 0) || (b.runs_count || 0) - (a.runs_count || 0);
        if (state.recipesSort === "runs") return (b.runs_count || 0) - (a.runs_count || 0) || (b.stars || 0) - (a.stars || 0);
        if (state.recipesSort === "alpha") return a.slug.localeCompare(b.slug);
        return (b.last_date || b.pushed_at || "").localeCompare(a.last_date || a.pushed_at || "") || (b.runs_count || 0) - (a.runs_count || 0);
      });

      const cntEl = document.getElementById("recipes-count-line");
      if (cntEl) cntEl.textContent = `Showing ${filtered.length} of ${all.length} recipes`;

      const gridEl = document.getElementById("recipes-grid-body");
      if (!gridEl) return;

      gridEl.innerHTML = filtered.length
        ? filtered
            .map((r) => {
              const spd = r.best_speed ? `${fmt(r.best_speed.value, 1)} ${r.best_speed.unit}` : "-";
              const spdLbl = r.best_speed ? r.best_speed.label : "Speed";
              const midLbl = r.best_prefill ? "Peak Prefill" : "Verified Runs";
              const midVal = r.best_prefill ? `${fmt(r.best_prefill.tps, 0)} tok/s` : (r.runs_count ? `${r.runs_count} ${r.runs_count === 1 ? "run" : "runs"}` : "-");
              const lg = r.best_logic ? `${r.best_logic.think_right}/${r.best_logic.think_n}` : (r.last_date ? r.last_date : "-");
              const lgLbl = r.best_logic ? "10-Q Logic" : "Updated";
              const cloneCmd = r.mirror_clone_cmd || r.clone_cmd;
              const rw = r.weights || {};
              const rWt = fmtGibRange(rw.weight_min_gib, rw.weight_max_gib);
              const rDisk = fmtGibRange(rw.disk_min_gib, rw.disk_max_gib);
              const tags = [
                ...(r.hardware || []).slice(0, 2).map((h) => `<span class="pill pill-info">${esc(h)}</span>`),
                ...(rw.types ? rw.types.slice(0, 2).map((x) => `<span class="wt-badge wt-${esc(x.kind || "other")}" title="${esc(x.label || x.short)}">${esc(x.short)}</span>`) : (r.formats || []).slice(0, 3).map((f) => `<span class="pill">${esc(f)}</span>`)),
                rWt !== "-" ? `<span class="pill">wt ${esc(rWt)}</span>` : "",
                rDisk !== "-" && rDisk !== rWt ? `<span class="pill">disk ${esc(rDisk)}</span>` : "",
                r.has_toml ? `<span class="pill pill-pass">recipe.toml</span>` : "",
                r.mirrored && r.files_count ? `<span class="pill">${r.files_count} files</span>` : "",
              ].join("");
              return `<article class="recipe-card" data-recipe-slug="${esc(r.slug)}">
                <div class="recipe-card-head">
                  <div>
                    <h3 class="recipe-card-title">${esc(r.title)}</h3>
                    <div class="recipe-card-slug">${esc(r.repo)}</div>
                  </div>
                  ${r.mirrored ? `<span class="pill pill-pass" title="Full git + files mirrored on Cloudflare">Mirrored</span>` : (r.stars ? `<span class="pill" title="GitHub stars">&#9733; ${r.stars}</span>` : "")}
                </div>
                <p class="recipe-card-desc">${esc(cleanRecipeDesc(r))}</p>
                <div class="recipe-card-tags">${tags}</div>
                <div class="recipe-card-metrics">
                  <div><div class="recipe-metric-label">${esc(spdLbl)}</div><div class="recipe-metric-val">${esc(spd)}</div></div>
                  <div><div class="recipe-metric-label">${esc(midLbl)}</div><div class="recipe-metric-val">${esc(midVal)}</div></div>
                  <div><div class="recipe-metric-label">${esc(lgLbl)}</div><div class="recipe-metric-val">${esc(lg)}</div></div>
                </div>
                <div class="recipe-card-actions">
                  <button type="button" class="btn btn-subtle btn-sm" data-copy-raw="${esc(cloneCmd)}">Copy git clone</button>
                  <div style="display:flex;gap:6px;align-items:center">
                    ${
                      r.archive_rel
                        ? `<a class="btn btn-subtle btn-sm" href="${esc(assetUrl(r.archive_rel))}" download="${esc(r.slug)}.tar.gz" onclick="event.stopPropagation()" title="Download ${r.archive_kind === "code-only" ? "code-only " : ""}archive (${fmtBytes(r.archive_bytes)})">.tar.gz</a>`
                        : `<a class="btn btn-subtle btn-sm" href="${esc(r.url)}" target="_blank" rel="noopener" onclick="event.stopPropagation()">GitHub</a>`
                    }
                    <a class="btn btn-primary btn-sm" href="${esc(routeUrl("recipe/" + encodeURIComponent(r.slug)))}" onclick="event.stopPropagation()">Open Recipe</a>
                  </div>
                </div>
              </article>`;
            })
            .join("")
        : `<div class="card" style="grid-column:1/-1;text-align:center"><p style="color:var(--ink-muted);margin:0">No recipes match the current filters.</p></div>`;

      bindRawCopyButtons(gridEl);
      gridEl.querySelectorAll("[data-recipe-slug]").forEach((card) => {
        card.addEventListener("click", () => openRecipe(card.dataset.recipeSlug));
      });
    }

    bindCopyButtons(app);
    drawRecipes();

    const searchEl = document.getElementById("recipes-search");
    if (searchEl) {
      searchEl.addEventListener("input", () => {
        state.recipesQuery = searchEl.value;
        drawRecipes();
      });
    }
    const hwEl = document.getElementById("recipes-hw");
    if (hwEl) {
      hwEl.addEventListener("change", () => {
        state.recipesHw = hwEl.value;
        drawRecipes();
      });
    }
    const fmtEl = document.getElementById("recipes-fmt");
    if (fmtEl) {
      fmtEl.addEventListener("change", () => {
        state.recipesFmt = fmtEl.value;
        drawRecipes();
      });
    }
    const sortEl = document.getElementById("recipes-sort");
    if (sortEl) {
      sortEl.addEventListener("change", () => {
        state.recipesSort = sortEl.value;
        drawRecipes();
      });
    }
  }

  function extractMarkdownToc(md) {
    if (!md) return [];
    const items = [];
    let inFence = false;
    md.replace(/\r\n/g, "\n").split("\n").forEach((line) => {
      const trim = line.trim();
      if (/^(`{3,}|~{3,})/.test(trim)) {
        inFence = !inFence;
        return;
      }
      if (inFence) return;
      const m = trim.match(/^##\s+(.+?)\s*#*$/);
      if (!m) return;
      const rawText = m[1];
      const hid = rawText.toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "");
      const label = rawText.replace(/\[([^\]]+)\]\([^)]+\)/g, "$1").replace(/[*_`]/g, "").trim();
      if (hid && label) items.push({ id: hid, label });
    });
    return items;
  }

  async function renderRecipeDetail(app, slug, params, docSlug) {
    const cleanSlug = decodeURIComponent(slug || "").trim();
    const entry = state.recipesBySlug[cleanSlug.toLowerCase()];
    if (!entry) {
      app.innerHTML = `<div class="card">
        <h2 class="card-title">Recipe not found: ${esc(cleanSlug)}</h2>
        <p class="card-sub"><a href="#/recipes">Browse all published recipes</a></p>
      </div>`;
      return;
    }

    app.innerHTML = `<div class="loading-shell"><div class="spinner"></div><p>Loading ${esc(entry.repo)}...</p></div>`;

    let detail = state.recipeDetailCache[entry.slug];
    if (!detail) {
      try {
        const resp = await fetch(assetUrl(`data/recipes/${encodeURIComponent(entry.slug)}.json`), { cache: "no-cache" });
        if (!resp.ok) throw new Error("HTTP " + resp.status);
        detail = await resp.json();
        state.recipeDetailCache[entry.slug] = detail;
      } catch (err) {
        detail = { ...entry, quickstart: entry.clone_cmd, readme_md: "", recipe_toml_raw: "", files: [], docs: [] };
      }
    }

    const filesList = Array.isArray(detail.files) ? detail.files : [];
    const filesByPath = {};
    const dirSet = new Set();
    filesList.forEach((f) => {
      filesByPath[f.path] = f;
      const parts = f.path.split("/");
      for (let i = 1; i < parts.length; i += 1) {
        dirSet.add(parts.slice(0, i).join("/"));
      }
    });
    const docsList = Array.isArray(detail.docs) ? detail.docs.filter((d) => d && d.slug && d.markdown) : [];
    const docsByPath = {};
    const docsBySlug = {};
    docsList.forEach((d) => {
      if (d.path) docsByPath[String(d.path).toLowerCase()] = d;
      docsBySlug[String(d.slug).toLowerCase()] = d;
    });
    const mdCtx = {
      mirrored: Boolean(detail.mirrored && filesList.length),
      filesByPath,
      dirs: dirSet,
      docsByPath,
    };

    const linkedTargets = (detail.targets || []).map((id) => state.byId[id]).filter(Boolean);
    const relatedRecipes = (detail.related_recipes || [])
      .map((s) => state.recipesBySlug[String(s || "").toLowerCase()])
      .filter(Boolean);
    const cfg = detail.config || {};
    const cfgItems = [
      ["Model Repo", cfg.model_repo],
      ["Model Revision", cfg.model_revision ? cfg.model_revision.slice(0, 12) : ""],
      ["Drafter Repo", cfg.drafter_repo],
      ["Engine Branch", cfg.engine_branch],
      ["Engine SHA", cfg.engine_sha ? cfg.engine_sha.slice(0, 12) : ""],
      ["Context Window", cfg.context ? fmt(cfg.context, 0) + " tok" : ""],
      ["Concurrency", cfg.parallel ? `${cfg.parallel} slots` : ""],
      ["Backbone Quant", cfg.backbone_quant],
      ["Prompt Cache", cfg.prompt_cache_gib ? `${cfg.prompt_cache_gib} GiB` : ""],
      ["Vision / PDF", cfg.vision !== undefined ? `vision=${cfg.vision}` + (cfg.vision_pdf ? " + PDF" : "") : ""],
      ["Bind Address", cfg.host && cfg.port ? `${cfg.host}:${cfg.port}` : ""],
    ].filter(([, v]) => v);

    const hfLinks = (detail.hf_repos || [])
      .map((r) => `<a class="pill pill-info" href="https://huggingface.co/${esc(r)}" target="_blank" rel="noopener">HF: ${esc(r)}</a>`)
      .join(" ");

    const relatedRecipesHtml = relatedRecipes.length
      ? `<div class="card" style="margin-bottom:20px">
          <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px;margin-bottom:14px">
            <h2 style="margin:0;font-size:16px">Supported Model Recipes (${relatedRecipes.length})</h2>
            <span style="font-size:12px;color:var(--ink-muted)">Turnkey serving recipes built and qualified with this process</span>
          </div>
          <div class="related-recipes-grid">
            ${relatedRecipes
              .map((rr) => {
                const primaryT = rr.primary_target ? state.byId[rr.primary_target] : null;
                const bs = rr.best_speed || (primaryT ? targetHeadlineSpeed(primaryT) : null);
                const bl = rr.best_logic;
                const logicStr = bl && bl.think_n
                  ? `${bl.off_right !== undefined && bl.off_right !== null ? `${bl.off_right}/${bl.off_n} -> ` : ""}${bl.think_right}/${bl.think_n} logic`
                  : "";
                return `<article class="related-recipe-card" data-open-recipe="${esc(rr.slug)}">
                  <div>
                    <div style="display:flex;flex-wrap:wrap;gap:6px;margin-bottom:8px">
                      ${(rr.hardware || []).map((h) => `<span class="pill pill-info">${esc(h)}</span>`).join("")}
                      ${(rr.formats || []).slice(0, 4).map((f) => `<span class="pill">${esc(f)}</span>`).join("")}
                    </div>
                    <h3 class="related-recipe-title">${esc(rr.title || rr.slug)}</h3>
                    <p class="related-recipe-desc">${esc(rr.description || rr.repo)}</p>
                  </div>
                  <div>
                    <div class="related-recipe-metrics" style="margin-bottom:10px">
                      ${bs ? `<span class="pill pill-pass">${fmt(bs.value, 1)} ${esc(bs.unit)}</span>` : ""}
                      ${logicStr ? `<span class="pill">${esc(logicStr)}</span>` : ""}
                      ${rr.runs_count ? `<span class="pill">${rr.runs_count} ${rr.runs_count === 1 ? "run" : "runs"}</span>` : ""}
                    </div>
                    <div class="related-recipe-actions">
                      <span style="font-family:var(--font-mono);font-size:11.5px;color:var(--ink-muted)">${esc(rr.slug)}</span>
                      <div style="display:flex;gap:6px">
                        ${primaryT ? `<a class="btn btn-ghost btn-sm" href="${esc(routeUrl("target/" + encodeURIComponent(primaryT.target)))}" onclick="event.stopPropagation()">Telemetry</a>` : ""}
                        <a class="btn btn-primary btn-sm" href="${esc(routeUrl("recipe/" + encodeURIComponent(rr.slug)))}" onclick="event.stopPropagation()">Open Recipe</a>
                      </div>
                    </div>
                  </div>
                </article>`;
              })
              .join("")}
          </div>
        </div>`
      : "";

    const linkedGameCards = [];
    const linkedDemoCards = [];
    linkedTargets.forEach((t) => {
      getTargetGames(t).forEach((dm) => {
        if (dm.hero_png || (dm.modes && Object.values(dm.modes).some((m) => m && m.hero_png))) {
          linkedGameCards.push({ t, dm });
        }
      });
      getTargetGpuShaders(t).forEach((dm) => {
        if (dm.hero_png || (dm.modes && Object.values(dm.modes).some((m) => m && m.hero_png))) {
          linkedDemoCards.push({ t, dm });
        }
      });
    });
    const linkedVoxelCards = [];
    linkedTargets.forEach((t) => {
      getTargetVoxels(t).forEach((vx) => {
        if (vx.hero_png || (vx.modes && Object.values(vx.modes).some((m) => m && m.hero_png))) {
          linkedVoxelCards.push({ t, vx });
        }
      });
    });
    linkedGameCards.sort((a, b) => demoSceneMeta(a.dm.scene_id).order - demoSceneMeta(b.dm.scene_id).order);
    linkedDemoCards.sort((a, b) => demoSceneMeta(a.dm.scene_id).order - demoSceneMeta(b.dm.scene_id).order);
    linkedVoxelCards.sort((a, b) => demoSceneMeta(a.vx.scene_id).order - demoSceneMeta(b.vx.scene_id).order);
    const linkedVideoTargets = linkedTargets.filter((t) => t && t.videos && t.videos.cases);
    const linkedImageTargets = linkedTargets.filter((t) => t && t.images && t.images.cases);
    const recipeImageHtml =
      linkedVideoTargets.map((t) => renderVideoGalleryCard(t, `${t.model_name || t.target} (${t.hw_short || ""})`)).join("") +
      linkedImageTargets.map((t) => renderImageGalleryCard(t, t.model_name || t.target)).join("");
    const recipeGameHtml = recipeImageHtml + (linkedGameCards.length
      ? `<div class="card" style="margin-bottom:20px">
          <div class="card-header">
            <div>
              <h2 class="card-title">Torchlight Depths: Self-Playing 3D Game Benchmark (${linkedGameCards.length} ${linkedGameCards.length === 1 ? "build" : "builds"})</h2>
              <p class="card-sub">Live headless Chrome Three.js dungeon action game output audited for FPS, attract-mode hero AI, <code>window.__game</code> API, first-input player handover, and zero console errors.</p>
            </div>
            <a class="btn btn-subtle btn-sm" href="#/modalities/games">Compare All Models &rarr;</a>
          </div>
          <div class="demo-compare-list">
            ${linkedGameCards.map(({ t, dm }, idx) => renderDemoComparisonRow(t, { ...dm, kind: "game" }, {
              sceneIndex: linkedGameCards.length > 1 ? idx + 1 : 0,
              showSceneTitle: true,
              showPromptDrawer: true,
            })).join("")}
          </div>
        </div>`
      : "");
    const recipeDemoHtml = recipeGameHtml + (linkedDemoCards.length
      ? `<div class="card" style="margin-bottom:20px">
          <div class="card-header">
            <div>
              <h2 class="card-title">Real-Time GPU Shaders &amp; Graphics Benchmarks (${linkedDemoCards.length} ${linkedDemoCards.length === 1 ? "demo" : "demos"})</h2>
              <p class="card-sub">Live headless Chrome WebGL2 GPU shader and simulation benchmarks with Thinking Off vs Thinking On side-by-side comparison and direct launch links.</p>
            </div>
            <a class="btn btn-subtle btn-sm" href="#/modalities/demos">Compare All Models &rarr;</a>
          </div>
          <div class="demo-compare-list">
            ${linkedDemoCards.map(({ t, dm }, idx) => renderDemoComparisonRow(t, dm, {
              sceneIndex: idx + 1,
              showSceneTitle: true,
              showPromptDrawer: true,
            })).join("")}
          </div>
        </div>`
      : "");
    const recipeVoxelHtml = recipeDemoHtml + (linkedVoxelCards.length
      ? `<div class="card" style="margin-bottom:20px">
          <div class="card-header">
            <div>
              <h2 class="card-title">3D Voxel Qualification Output (${linkedVoxelCards.length} ${linkedVoxelCards.length === 1 ? "demo" : "demos"})</h2>
              <p class="card-sub">Live headless Chrome WebGL renders and z-fighting audits generated during qualification, ordered cleanly by scene.</p>
            </div>
            <a class="btn btn-subtle btn-sm" href="#/modalities/voxel">Compare All Models &rarr;</a>
          </div>
          <div class="demo-compare-list">
            ${linkedVoxelCards.map(({ t, vx }, idx) => renderDemoComparisonRow(t, vx, {
              sceneIndex: idx + 1,
              showSceneTitle: true,
              showPromptDrawer: true,
            })).join("")}
          </div>
        </div>`
      : "");

    const targetsHtml = linkedTargets.length
      ? `<div class="card" style="margin-bottom:20px">
          <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:12px">
            <h2 style="margin:0;font-size:16px">Live Verified Telemetry (${linkedTargets.length} ${linkedTargets.length === 1 ? "target" : "targets"})</h2>
            <span style="font-size:12px;color:var(--ink-muted)">Click any target for full run dossiers &amp; charts</span>
          </div>
          <div class="table-wrap">
            <table class="data-table">
              <thead>
                <tr>
                  <th>Target</th>
                  <th>Type</th>
                  <th class="num">Weights</th>
                  <th class="num">Disk</th>
                  <th>Hardware</th>
                  <th>1-Stream Speed</th>
                  <th>Cold Prefill</th>
                  <th>10-Q Logic</th>
                  <th>Runs</th>
                  <th></th>
                </tr>
              </thead>
              <tbody>
                ${linkedTargets
                  .map((t) => {
                    const hs = targetHeadlineSpeed(t);
                    const pf = (t.prefill || []).length ? `${fmt(Math.max(...t.prefill.map((p) => p.tps || 0)), 0)} tok/s` : "-";
                    const lg = t.logic && t.logic.thinking && t.logic.thinking.n
                      ? `${t.logic.off ? t.logic.off.right + "/" + t.logic.off.n + " -> " : ""}${t.logic.thinking.right}/${t.logic.thinking.n}`
                      : "-";
                    return `<tr style="cursor:pointer" data-open-target="${esc(t.target)}">
                      <td><strong>${esc(t.target)}</strong><div style="font-size:11.5px;color:var(--ink-muted)">${esc(t.model_name)}</div></td>
                      <td>${wtBadge(t.weights)}</td>
                      <td class="num">${wtSizeCell(t.weights)}</td>
                      <td class="num">${diskSizeCell(t.weights)}</td>
                      <td>${hwBadge(t)}</td>
                      <td class="num">${hs ? `${fmt(hs.value, 1)} ${esc(hs.unit)}` : "-"}</td>
                      <td class="num">${esc(pf)}</td>
                      <td class="num">${esc(lg)}</td>
                      <td class="num">${t.runs_count}</td>
                      <td>
                        <div style="display:flex;gap:6px;justify-content:flex-end">
                          ${t.logic ? `<a class="btn btn-ghost btn-sm" href="#/logic/${encodeURIComponent(t.target)}" onclick="event.stopPropagation()">Logic</a>` : ""}
                          <a class="btn btn-primary btn-sm" href="#/target/${encodeURIComponent(t.target)}" onclick="event.stopPropagation()">Dossier</a>
                        </div>
                      </td>
                    </tr>`;
                  })
                  .join("")}
              </tbody>
            </table>
          </div>
        </div>`
      : "";

    const readmeHtml = renderMarkdown(detail.readme_md, detail.owner, detail.slug, detail.branch, mdCtx);
    const renderedDocs = docsList.map((d) => ({
      ...d,
      tabKey: `doc:${d.slug}`,
      toc: extractMarkdownToc(d.markdown),
      html: renderMarkdown(d.markdown, detail.owner, detail.slug, detail.branch, mdCtx),
      ghUrl: `https://github.com/${detail.owner}/${detail.slug}/blob/${detail.branch || "main"}/${d.path}`,
    }));
    const hasToml = Boolean(detail.recipe_toml_raw);
    const hasFiles = filesList.length > 0;
    const activeQuickstart = (detail.mirrored && detail.mirror_quickstart) ? detail.mirror_quickstart : (detail.quickstart || detail.clone_cmd);
    const origQuickstart = detail.quickstart || detail.clone_cmd;
    const hasAlternateQuickstart = false;
    const mirrorCloneCmd = detail.mirror_clone_cmd || detail.clone_cmd;

    const reqTab = params && params.get ? (params.get("tab") || "") : "";
    const reqFile = params && params.get ? (params.get("file") || "") : "";
    const reqDir = params && params.get ? (params.get("dir") || "") : "";
    const cleanDocSlug = decodeURIComponent(docSlug || "").trim().toLowerCase();
    let initialTab = "readme";
    if (cleanDocSlug && docsBySlug[cleanDocSlug]) {
      initialTab = `doc:${docsBySlug[cleanDocSlug].slug}`;
    } else if (reqTab && docsBySlug[reqTab.toLowerCase()]) {
      initialTab = `doc:${docsBySlug[reqTab.toLowerCase()].slug}`;
    } else if ((reqTab === "files" || reqFile || reqDir) && hasFiles) {
      initialTab = "files";
    } else if (reqTab === "toml" && hasToml) {
      initialTab = "toml";
    }
    const primaryDoc = renderedDocs.length ? renderedDocs[0] : null;

    app.innerHTML = `
      <div style="margin-bottom:12px;display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:8px">
        <a href="#/recipes" class="btn btn-ghost btn-sm">&larr; All Recipes</a>
        ${
          detail.mirrored
            ? `<span style="font-family:var(--font-mono);font-size:11.5px;color:var(--ink-muted)">Mirrored HEAD <code>${esc((detail.head_sha || "").slice(0, 10))}</code>${detail.head_date ? ` (${esc(detail.head_date)})` : ""} &middot; ${filesList.length} files (${fmtBytes(detail.tree_bytes)})</span>`
            : ""
        }
      </div>

      <section class="page-head">
        <div>
          <div style="display:flex;flex-wrap:wrap;gap:6px;margin-bottom:8px">
            ${detail.mirrored ? `<span class="pill pill-pass">Cloudflare Mirror</span>` : ""}
            ${(detail.hardware || []).map((h) => `<span class="pill pill-info">${esc(h)}</span>`).join("")}
            ${(detail.formats || []).map((f) => `<span class="pill">${esc(f)}</span>`).join("")}
            ${detail.engine ? `<span class="pill pill-pass">${esc(detail.engine)}</span>` : ""}
          </div>
          <h1 class="page-title">${esc(detail.title)}</h1>
          <p class="page-sub">${esc(detail.description || detail.repo)}</p>
          ${hfLinks ? `<div style="display:flex;flex-wrap:wrap;gap:6px;margin-top:10px">${hfLinks}</div>` : ""}
        </div>
        <div class="page-actions" style="flex-wrap:wrap">
          ${
            primaryDoc
              ? `<button type="button" class="btn btn-primary btn-sm" data-open-doc-tab="${esc(primaryDoc.tabKey)}">${esc(primaryDoc.tab_label || primaryDoc.title)}${primaryDoc.entries ? ` (${primaryDoc.entries})` : ""}</button>`
              : ""
          }
          ${
            detail.archive_rel
              ? `<a class="btn ${primaryDoc ? "btn-ghost" : "btn-primary"} btn-sm" href="${esc(assetUrl(detail.archive_rel))}" download="${esc(detail.slug)}.tar.gz" title="${detail.archive_kind === "code-only" ? "Code-only archive (use git clone for large evidence images)" : "Download full repository snapshot"}">Download .tar.gz (${fmtBytes(detail.archive_bytes)})</a>`
              : ""
          }
          <button type="button" class="btn ${(detail.archive_rel || primaryDoc) ? "btn-ghost" : "btn-primary"} btn-sm" data-copy-raw="${esc(mirrorCloneCmd)}">Copy Mirror Clone</button>
          <button type="button" class="btn btn-ghost btn-sm" data-copy-link="recipe/${encodeURIComponent(detail.slug)}/">Copy Permalink</button>
          ${
            !detail.mirrored
              ? `<a class="btn btn-ghost btn-sm" href="${esc(detail.url)}" target="_blank" rel="noopener" title="Upstream GitHub URL">${GH_SVG} GitHub</a>`
              : ""
          }
        </div>
      </section>

      ${relatedRecipesHtml}

      <div class="recipe-quickstart" style="margin-bottom:20px">
        <div class="recipe-quickstart-bar">
          <span id="qs-label">${detail.mirrored ? `Mirror Quickstart (${esc(detail.repo)} via recipes.c21r.com)` : `Quickstart (${esc(detail.repo)})`}</span>
          <div style="display:flex;gap:6px;align-items:center">
            ${hasAlternateQuickstart ? `<button type="button" class="btn btn-ghost btn-sm" id="qs-toggle-btn">Show GitHub URLs</button>` : ""}
            <button type="button" class="btn btn-ghost btn-sm" id="qs-copy-btn" data-copy-raw="${esc(activeQuickstart)}">Copy Commands</button>
          </div>
        </div>
        <pre><code id="qs-code">${esc(activeQuickstart)}</code></pre>
      </div>

      ${targetsHtml}

      ${recipeVoxelHtml}

      <section class="card" id="recipe-docs-card">
        <div class="recipe-tabs">
          <button type="button" class="recipe-tab-btn ${initialTab === "readme" ? "active" : ""}" data-rtab="readme">Documentation (README.md)</button>
          ${renderedDocs
            .map(
              (d) =>
                `<button type="button" class="recipe-tab-btn ${initialTab === d.tabKey ? "active" : ""}" data-rtab="${esc(d.tabKey)}">${esc(d.tab_label || d.title)}${d.entries ? ` (${d.entries})` : ""}</button>`
            )
            .join("")}
          ${hasFiles ? `<button type="button" class="recipe-tab-btn ${initialTab === "files" ? "active" : ""}" data-rtab="files">Files (${filesList.length})</button>` : ""}
          ${hasToml ? `<button type="button" class="recipe-tab-btn ${initialTab === "toml" ? "active" : ""}" data-rtab="toml">Pinned Config (${esc(detail.recipe_toml_name || "recipe.toml")})</button>` : ""}
        </div>

        <div id="rtab-readme" class="recipe-prose" ${initialTab !== "readme" ? "hidden" : ""}>
          ${readmeHtml}
        </div>

        ${renderedDocs
          .map(
            (d) => `<div id="rtab-doc-${esc(d.slug)}" data-doc-panel="${esc(d.tabKey)}" ${initialTab !== d.tabKey ? "hidden" : ""}>
              <div class="doc-header-bar">
                <span><strong>${esc(d.title)}</strong> &middot; <code>${esc(d.path)}</code>${d.entries ? ` &middot; ${d.entries} entries` : ""}</span>
                <div style="display:flex;gap:6px;flex-wrap:wrap">
                  <button type="button" class="btn btn-ghost btn-sm" data-copy-link="recipe/${encodeURIComponent(detail.slug)}/${encodeURIComponent(d.slug)}/">Copy Link</button>
                  ${
                    detail.mirrored
                      ? `<a class="btn btn-ghost btn-sm" href="${esc(assetUrl(`raw/${encodeURIComponent(detail.slug)}/${encodePathSegments(d.path)}`))}" target="_blank" rel="noopener">Raw (.md)</a>${
                          hasFiles ? `<button type="button" class="btn btn-ghost btn-sm" data-rtab="files">Browse Files</button>` : ""
                        }`
                      : `<a class="btn btn-ghost btn-sm" href="${esc(d.ghUrl)}" target="_blank" rel="noopener">${GH_SVG} Source on GitHub</a>`
                  }
                </div>
              </div>
              ${
                d.toc.length > 3
                  ? `<details class="doc-toc" open>
                      <summary>Jump to Entry (${d.toc.length} sections)</summary>
                      <ul class="doc-toc-list">
                        ${d.toc.map((it) => `<li><a href="#${esc(it.id)}" data-scroll-id="${esc(it.id)}">${esc(it.label)}</a></li>`).join("")}
                      </ul>
                    </details>`
                  : ""
              }
              <div class="recipe-prose">
                ${d.html}
              </div>
            </div>`
          )
          .join("")}

        ${
          hasFiles
            ? `<div id="rtab-files" ${initialTab !== "files" ? "hidden" : ""}>
                <div class="file-browser-bar">
                  <div class="file-breadcrumbs" id="fb-breadcrumbs"></div>
                  <div style="display:flex;gap:8px;align-items:center;flex-wrap:wrap">
                    <input type="search" id="fb-filter" class="input" style="min-width:210px;padding:6px 10px;font-size:12.5px" placeholder="Filter files in repo...">
                    ${
                      detail.archive_rel
                        ? `<a class="btn btn-ghost btn-sm" href="${esc(assetUrl(detail.archive_rel))}" download="${esc(detail.slug)}.tar.gz">${detail.archive_kind === "code-only" ? "Code .tar.gz" : "Download .tar.gz"}</a>`
                        : ""
                    }
                  </div>
                </div>
                <div class="file-tree-list" id="fb-tree"></div>
                <div id="fb-viewer"></div>
              </div>`
            : ""
        }

        ${
          hasToml
            ? `<div id="rtab-toml" ${initialTab !== "toml" ? "hidden" : ""}>
                ${
                  cfgItems.length
                    ? `<div class="recipe-config-grid">${cfgItems.map(([k, v]) => `<div class="recipe-config-item"><div class="k">${esc(k)}</div><div class="v">${esc(v)}</div></div>`).join("")}</div>`
                    : ""
                }
                <div class="recipe-quickstart">
                  <div class="recipe-quickstart-bar">
                    <span>${esc(detail.recipe_toml_name || "recipe.toml")}</span>
                    <button type="button" class="btn btn-ghost btn-sm" data-copy-raw="${esc(detail.recipe_toml_raw)}">Copy TOML</button>
                  </div>
                  <pre><code>${esc(detail.recipe_toml_raw)}</code></pre>
                </div>
              </div>`
            : ""
        }
      </section>
    `;

    bindCopyButtons(app);
    bindRawCopyButtons(app);
    bindImageGallery(app);

    if (hasAlternateQuickstart) {
      let showingMirror = true;
      const tBtn = document.getElementById("qs-toggle-btn");
      const codeEl = document.getElementById("qs-code");
      const lblEl = document.getElementById("qs-label");
      const cpBtn = document.getElementById("qs-copy-btn");
      if (tBtn && codeEl && cpBtn) {
        tBtn.addEventListener("click", () => {
          showingMirror = !showingMirror;
          const next = showingMirror ? activeQuickstart : origQuickstart;
          codeEl.textContent = next;
          cpBtn.dataset.copyRaw = next;
          tBtn.textContent = showingMirror ? "Show GitHub URLs" : "Show Mirror URLs";
          if (lblEl) {
            lblEl.textContent = showingMirror
              ? `Mirror Quickstart (${detail.repo} via recipes.c21r.com)`
              : `Original GitHub Quickstart (${detail.repo})`;
          }
        });
      }
    }

    app.querySelectorAll("[data-open-target]").forEach((row) => {
      row.addEventListener("click", () => openTarget(row.dataset.openTarget));
    });
    app.querySelectorAll("[data-open-recipe]").forEach((card) => {
      card.addEventListener("click", () => openRecipe(card.dataset.openRecipe));
    });

    function switchTab(tab, updateUrl) {
      app.querySelectorAll("[data-rtab]").forEach((b) => b.classList.toggle("active", b.dataset.rtab === tab));
      const rEl = document.getElementById("rtab-readme");
      const fEl = document.getElementById("rtab-files");
      const tEl = document.getElementById("rtab-toml");
      if (rEl) rEl.hidden = tab !== "readme";
      if (fEl) fEl.hidden = tab !== "files";
      if (tEl) tEl.hidden = tab !== "toml";
      app.querySelectorAll("[data-doc-panel]").forEach((p) => {
        p.hidden = p.dataset.docPanel !== tab;
      });
      if (tab.startsWith("doc:")) {
        const ds = tab.slice(4);
        const docObj = docsBySlug[ds.toLowerCase()];
        if (docObj) {
          document.title = `${docObj.title} | ${detail.title} | recipes.c21r.com`;
          if (updateUrl) syncHash(`#/recipe/${encodeURIComponent(detail.slug)}/${encodeURIComponent(docObj.slug)}`);
        }
      } else {
        document.title = `${detail.title} | recipes.c21r.com`;
        if (updateUrl) {
          if (tab === "readme") syncHash(`#/recipe/${encodeURIComponent(detail.slug)}`);
          else if (tab === "toml") syncHash(`#/recipe/${encodeURIComponent(detail.slug)}?tab=toml`);
          else if (tab === "files") syncHash(`#/recipe/${encodeURIComponent(detail.slug)}?tab=files`);
        }
      }
    }

    app.querySelectorAll("[data-rtab]").forEach((btn) => {
      btn.addEventListener("click", () => switchTab(btn.dataset.rtab, true));
    });
    app.querySelectorAll("[data-open-doc-tab]").forEach((btn) => {
      btn.addEventListener("click", () => {
        switchTab(btn.dataset.openDocTab, true);
        const card = document.getElementById("recipe-docs-card");
        if (card) card.scrollIntoView({ behavior: "smooth", block: "start" });
      });
    });
    app.querySelectorAll("[data-scroll-id]").forEach((link) => {
      link.addEventListener("click", (e) => {
        e.preventDefault();
        const targetEl = document.getElementById(link.dataset.scrollId);
        if (targetEl) targetEl.scrollIntoView({ behavior: "smooth", block: "start" });
      });
    });

    // Interactive repository file browser & inline viewer
    if (hasFiles) {
      let currentDir = reqDir.replace(/^\/+|\/+$/g, "");
      let selectedFile = reqFile.replace(/^\/+/, "");
      if (selectedFile && !currentDir && selectedFile.includes("/")) {
        currentDir = selectedFile.slice(0, selectedFile.lastIndexOf("/"));
      }
      let filterText = "";

      const crumbsEl = document.getElementById("fb-breadcrumbs");
      const treeEl = document.getElementById("fb-tree");
      const viewerEl = document.getElementById("fb-viewer");
      const filterEl = document.getElementById("fb-filter");

      function renderBreadcrumbs() {
        if (!crumbsEl) return;
        const parts = currentDir ? currentDir.split("/").filter(Boolean) : [];
        const items = [
          `<button type="button" class="file-crumb-btn ${parts.length === 0 ? "current" : ""}" data-fb-dir="">${esc(detail.slug)}</button>`,
        ];
        let acc = "";
        parts.forEach((seg, idx) => {
          acc = acc ? `${acc}/${seg}` : seg;
          const isLast = idx === parts.length - 1;
          items.push(`<span class="file-crumb-sep">/</span>`);
          items.push(`<button type="button" class="file-crumb-btn ${isLast ? "current" : ""}" data-fb-dir="${esc(acc)}">${esc(seg)}</button>`);
        });
        crumbsEl.innerHTML = items.join("");
        crumbsEl.querySelectorAll("[data-fb-dir]").forEach((btn) => {
          btn.addEventListener("click", () => {
            currentDir = btn.dataset.fbDir || "";
            filterText = "";
            if (filterEl) filterEl.value = "";
            renderTree();
            renderBreadcrumbs();
            syncHash(`#/recipe/${encodeURIComponent(detail.slug)}?tab=files${currentDir ? "&dir=" + encodeURIComponent(currentDir) : ""}`);
          });
        });
      }

      async function openFile(relPath) {
        selectedFile = relPath;
        renderTree();
        if (!viewerEl) return;
        const meta = filesByPath[relPath];
        if (!meta) {
          viewerEl.innerHTML = `<div class="file-viewer"><div class="file-viewer-head"><span>File not found: ${esc(relPath)}</span></div></div>`;
          return;
        }
        const rawUrl = assetUrl(`raw/${encodeURIComponent(detail.slug)}/${encodePathSegments(relPath)}`);
        syncHash(`#/recipe/${encodeURIComponent(detail.slug)}?tab=files&file=${encodeURIComponent(relPath)}`);

        if (meta.kind === "image") {
          viewerEl.innerHTML = `
            <div class="file-viewer">
              <div class="file-viewer-head">
                <span>${esc(relPath)} (${fmtBytes(meta.size)})</span>
                <a class="btn btn-ghost btn-sm" href="${esc(rawUrl)}" target="_blank" rel="noopener">Open Raw</a>
              </div>
              <div class="file-viewer-media"><img src="${esc(rawUrl)}" alt="${esc(relPath)}"></div>
            </div>`;
          return;
        }
        if (meta.kind === "audio") {
          viewerEl.innerHTML = `
            <div class="file-viewer">
              <div class="file-viewer-head">
                <span>${esc(relPath)} (${fmtBytes(meta.size)})</span>
                <a class="btn btn-ghost btn-sm" href="${esc(rawUrl)}" download>Download Audio</a>
              </div>
              <div class="file-viewer-media"><audio controls src="${esc(rawUrl)}"></audio></div>
            </div>`;
          return;
        }
        if (meta.kind !== "text" || meta.size > 512 * 1024) {
          viewerEl.innerHTML = `
            <div class="file-viewer">
              <div class="file-viewer-head">
                <span>${esc(relPath)} (${fmtBytes(meta.size)})</span>
                <a class="btn btn-primary btn-sm" href="${esc(rawUrl)}" target="_blank" rel="noopener" download>Download Raw File</a>
              </div>
              <div class="file-viewer-body" style="color:var(--ink-muted)">
                ${meta.kind === "text" ? "File is larger than 512 KB. Use Download Raw File to open it." : "Binary file preview not shown inline. Use Download Raw File to fetch it."}
              </div>
            </div>`;
          return;
        }

        viewerEl.innerHTML = `<div class="file-viewer"><div class="file-viewer-head"><span>Loading ${esc(relPath)}...</span></div></div>`;
        try {
          const resp = await fetch(rawUrl);
          if (!resp.ok) throw new Error("HTTP " + resp.status);
          const text = await resp.text();
          const lines = text.split("\n");
          const isDiff = /\.(patch|diff)$/i.test(relPath);
          const baseName = relPath.split("/").pop() || "file";
          const bodyHtml = isDiff
            ? lines
                .map((ln) => {
                  const e = esc(ln) || " ";
                  if (ln.startsWith("+++ ") || ln.startsWith("--- ") || ln.startsWith("diff --git ") || ln.startsWith("index ")) {
                    return `<span class="diff-line diff-hdr">${e}</span>`;
                  }
                  if (ln.startsWith("@@ ")) {
                    return `<span class="diff-line diff-hunk">${e}</span>`;
                  }
                  if (ln.startsWith("+")) {
                    return `<span class="diff-line diff-add">${e}</span>`;
                  }
                  if (ln.startsWith("-")) {
                    return `<span class="diff-line diff-del">${e}</span>`;
                  }
                  return `<span class="diff-line">${e}</span>`;
                })
                .join("")
            : esc(text);
          viewerEl.innerHTML = `
            <div class="file-viewer">
              <div class="file-viewer-head">
                <span>${esc(relPath)} (${fmtBytes(meta.size)}, ${lines.length.toLocaleString()} lines)</span>
                <div style="display:flex;gap:6px">
                  <button type="button" class="btn btn-ghost btn-sm" id="fb-copy-file-btn">Copy File</button>
                  ${isDiff ? `<a class="btn btn-ghost btn-sm" href="${esc(rawUrl)}" download="${esc(baseName)}">Download</a>` : ""}
                  <a class="btn btn-ghost btn-sm" href="${esc(rawUrl)}" target="_blank" rel="noopener">Raw</a>
                </div>
              </div>
              <pre class="file-viewer-body${isDiff ? " is-diff" : ""}"><code>${bodyHtml}</code></pre>
            </div>`;
          const copyFileBtn = document.getElementById("fb-copy-file-btn");
          if (copyFileBtn) {
            copyFileBtn.addEventListener("click", (e) => {
              e.preventDefault();
              e.stopPropagation();
              copyText(text, copyFileBtn);
            });
          }
        } catch (err) {
          viewerEl.innerHTML = `<div class="file-viewer"><div class="file-viewer-head"><span>Failed to load ${esc(relPath)}: ${esc(err.message)}</span><a class="btn btn-ghost btn-sm" href="${esc(rawUrl)}" target="_blank" rel="noopener">Open Raw</a></div></div>`;
        }
      }

      function renderTree() {
        if (!treeEl) return;
        const qf = filterText.trim().toLowerCase();
        const rows = [];

        if (qf) {
          const matched = filesList.filter((f) => f.path.toLowerCase().includes(qf)).slice(0, 200);
          matched.forEach((f) => {
            const rawUrl = assetUrl(`raw/${encodeURIComponent(detail.slug)}/${encodePathSegments(f.path)}`);
            rows.push(
              `<div class="file-row ${selectedFile === f.path ? "selected" : ""}" data-fb-file="${esc(f.path)}">
                <span class="file-row-name">${esc(f.path)}</span>
                <span class="file-row-meta">
                  <span>${fmtBytes(f.size)}</span>
                  <a class="btn btn-ghost btn-sm" href="${esc(rawUrl)}" target="_blank" rel="noopener" onclick="event.stopPropagation()">Raw</a>
                </span>
              </div>`
            );
          });
          if (!rows.length) {
            rows.push(`<div class="file-row"><span class="file-row-name" style="color:var(--ink-muted)">No files matching "${esc(qf)}"</span></div>`);
          }
        } else {
          if (currentDir) {
            const parent = currentDir.includes("/") ? currentDir.slice(0, currentDir.lastIndexOf("/")) : "";
            rows.push(
              `<div class="file-row" data-fb-open-dir="${esc(parent)}">
                <span class="file-row-name is-dir">..</span>
                <span class="file-row-meta">Parent folder</span>
              </div>`
            );
          }
          const prefix = currentDir ? `${currentDir}/` : "";
          const dirCounts = {};
          const directFiles = [];
          filesList.forEach((f) => {
            if (!f.path.startsWith(prefix)) return;
            const rem = f.path.slice(prefix.length);
            const slash = rem.indexOf("/");
            if (slash !== -1) {
              const dname = rem.slice(0, slash);
              dirCounts[dname] = (dirCounts[dname] || 0) + 1;
            } else {
              directFiles.push(f);
            }
          });
          Object.keys(dirCounts)
            .sort((a, b) => a.localeCompare(b))
            .forEach((dname) => {
              const fullDir = prefix + dname;
              rows.push(
                `<div class="file-row" data-fb-open-dir="${esc(fullDir)}">
                  <span class="file-row-name is-dir">${esc(dname)}/</span>
                  <span class="file-row-meta">${dirCounts[dname]} ${dirCounts[dname] === 1 ? "file" : "files"}</span>
                </div>`
              );
            });
          directFiles
            .sort((a, b) => a.path.localeCompare(b.path))
            .forEach((f) => {
              const fname = f.path.slice(prefix.length);
              const rawUrl = assetUrl(`raw/${encodeURIComponent(detail.slug)}/${encodePathSegments(f.path)}`);
              rows.push(
                `<div class="file-row ${selectedFile === f.path ? "selected" : ""}" data-fb-file="${esc(f.path)}">
                  <span class="file-row-name">${esc(fname)}</span>
                  <span class="file-row-meta">
                    <span>${fmtBytes(f.size)}</span>
                    <a class="btn btn-ghost btn-sm" href="${esc(rawUrl)}" target="_blank" rel="noopener" onclick="event.stopPropagation()">Raw</a>
                  </span>
                </div>`
              );
            });
        }

        treeEl.innerHTML = rows.join("");
        treeEl.querySelectorAll("[data-fb-open-dir]").forEach((row) => {
          row.addEventListener("click", () => {
            currentDir = row.dataset.fbOpenDir || "";
            renderTree();
            renderBreadcrumbs();
            syncHash(`#/recipe/${encodeURIComponent(detail.slug)}?tab=files${currentDir ? "&dir=" + encodeURIComponent(currentDir) : ""}`);
          });
        });
        treeEl.querySelectorAll("[data-fb-file]").forEach((row) => {
          row.addEventListener("click", () => openFile(row.dataset.fbFile));
        });
      }

      if (filterEl) {
        filterEl.addEventListener("input", () => {
          filterText = filterEl.value;
          renderTree();
        });
      }

      renderBreadcrumbs();
      renderTree();
      if (selectedFile && filesByPath[selectedFile]) {
        openFile(selectedFile);
      }
    }
  }

  /* Router Dispatch */

  async function render() {
    if (!state.data) return;
    C.hideTooltip();
    const { name, arg, rest, params } = currentRoute();
    const app = document.getElementById("app");
    updateActiveNav(name === "target" ? "models" : (name === "recipe" ? "recipes" : name), arg);
    syncCompareUI();

    window.scrollTo({ top: 0, behavior: "instant" });

    switch (name) {
      case "recipes":
        if (arg) {
          const docArg = rest[1] || null;
          await renderRecipeDetail(app, arg, params, docArg);
          const recE = state.recipesBySlug[decodeURIComponent(arg || "").toLowerCase()];
          if (recE) {
            const matchedDoc = docArg && Array.isArray(recE.docs)
              ? recE.docs.find((d) => (d.slug || "").toLowerCase() === docArg.toLowerCase())
              : null;
            document.title = matchedDoc
              ? `${matchedDoc.title} | ${recE.title} | recipes.c21r.com`
              : `${recE.title} | recipes.c21r.com`;
          }
        } else {
          document.title = "Published Recipes | recipes.c21r.com";
          renderRecipes(app, params);
        }
        break;
      case "recipe":
        if (arg) {
          const docArg = rest[1] || null;
          await renderRecipeDetail(app, arg, params, docArg);
          const recE = state.recipesBySlug[decodeURIComponent(arg || "").toLowerCase()];
          if (recE) {
            const matchedDoc = docArg && Array.isArray(recE.docs)
              ? recE.docs.find((d) => (d.slug || "").toLowerCase() === docArg.toLowerCase())
              : null;
            document.title = matchedDoc
              ? `${matchedDoc.title} | ${recE.title} | recipes.c21r.com`
              : `${recE.title} | recipes.c21r.com`;
          }
        } else {
          document.title = "Published Recipes | recipes.c21r.com";
          renderRecipes(app, params);
        }
        break;
      case "models":
        if (arg) await renderModelDetail(app, arg);
        else renderModels(app);
        break;
      case "leaderboard":
        document.title = "Master Leaderboard | recipe-harness";
        renderLeaderboard(app);
        break;
      case "charts":
        document.title = "Charts Studio | recipe-harness";
        renderCharts(app);
        break;
      case "quant":
        document.title = "Quantization & Drafting Showdowns | recipe-harness";
        renderQuant(app, arg);
        break;
      case "logic":
        document.title = "10-Question Logic Assessment | recipe-harness";
        await renderLogic(app, rest, params, { fromRoute: true });
        break;
      case "modalities":
        document.title = "Specialized Modalities Hub | recipe-harness";
        renderModalities(app, arg);
        break;
      case "compare":
        document.title = "Side-by-Side Target Comparator | recipe-harness";
        renderCompare(app, params);
        break;
      case "target":
        await renderTargetDossier(app, arg || "", rest.slice(1).join("/") || null, params);
        if (arg && state.byId[arg]) document.title = `${state.byId[arg].model_name} (${arg}) | recipe-harness`;
        break;
      case "notes":
        document.title = "Methodology & Field Notes | recipe-harness";
        renderNotes(app);
        break;
      case "overview":
      default:
        document.title = "recipe-harness | Served Model Telemetry & Benchmark Ledger";
        updateActiveNav("overview");
        renderOverview(app);
        break;
    }
  }

  /* Bootstrap */

  function normalizeShellLinks() {
    if (window.location.protocol === "file:") return;
    document.querySelectorAll("#topbar a.brand").forEach((a) => {
      a.setAttribute("href", routeUrl("overview"));
    });
    document.querySelectorAll("#nav-links a[data-route], #mobile-nav a[data-route]").forEach((a) => {
      const r = a.dataset.route || "overview";
      a.setAttribute("href", routeUrl(r));
    });
    const mdEl = document.getElementById("footer-stats-md");
    if (mdEl) mdEl.setAttribute("href", assetUrl("raw/recipe-harness/STATS.md"));
    const pdfEl = document.getElementById("footer-stats-pdf");
    if (pdfEl) pdfEl.setAttribute("href", assetUrl("raw/recipe-harness/STATS.pdf"));
    const jsonEl = document.getElementById("footer-summary-json") || document.querySelector('footer a[href$="data/summary.json"]');
    if (jsonEl) jsonEl.setAttribute("href", assetUrl("data/summary.json"));
  }

  async function boot() {
    initTheme();
    initSearchModal();
    normalizeShellLinks();

    document.getElementById("compare-clear").addEventListener("click", () => {
      state.compareIds = [];
      syncCompareUI();
      document.querySelectorAll(".cmp-check").forEach((cb) => { cb.checked = false; });
    });
    document.getElementById("compare-go").addEventListener("click", () => {
      navigate("#/compare?t=" + encodeURIComponent(state.compareIds.join(",")));
    });

    try {
      const resp = await fetch(assetUrl("data/summary.json"), { cache: "no-cache" });
      if (!resp.ok) throw new Error("HTTP " + resp.status);
      state.data = await resp.json();
      state.byId = {};
      state.data.targets.forEach((t) => { state.byId[t.target] = t; });
      state.modelsBySlug = {};
      (state.data.models || []).forEach((mod) => { state.modelsBySlug[mod.slug] = mod; });
      state.recipesBySlug = {};
      (state.data.recipes || []).forEach((rec) => { state.recipesBySlug[rec.slug.toLowerCase()] = rec; });
      const stampEl = document.getElementById("footer-stamp");
      if (stampEl) stampEl.textContent = "Updated " + state.data.generated_utc;
      if (mirrorEnabled()) {
        const mdEl = document.getElementById("footer-stats-md");
        if (mdEl) mdEl.href = assetUrl("raw/recipe-harness/STATS.md");
        const pdfEl = document.getElementById("footer-stats-pdf");
        if (pdfEl) pdfEl.href = assetUrl("raw/recipe-harness/STATS.pdf");
        const topRepoEl = document.getElementById("topbar-repo-link");
        if (topRepoEl) {
          topRepoEl.href = routeUrl("recipes");
          topRepoEl.removeAttribute("target");
          topRepoEl.title = "Mirrored Recipes & GitHub Repositories (recipes.c21r.com)";
        }
      }
      // Route all internal links (#/... and clean path URLs) through History API so browser URLs stay clean and shareable
      document.addEventListener("click", (e) => {
        if (e.defaultPrevented || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
        const a = e.target && e.target.closest ? e.target.closest("a[href]") : null;
        if (!a || a.hasAttribute("download")) return;
        const tgt = a.getAttribute("target");
        if (tgt && tgt !== "_self") return;
        if (a.dataset && a.dataset.route) {
          e.preventDefault();
          navigate("#/" + a.dataset.route);
          return;
        }
        if (a.classList && a.classList.contains("brand")) {
          e.preventDefault();
          navigate("#/overview");
          return;
        }
        const rawHref = a.getAttribute("href") || "";
        if (rawHref.startsWith("#/")) {
          e.preventDefault();
          navigate(rawHref);
          return;
        }
        if (window.location.protocol === "file:" || rawHref.startsWith("#") || /^(mailto:|javascript:)/i.test(rawHref)) return;
        try {
          const parsed = new URL(a.href, window.location.href);
          if (parsed.origin !== window.location.origin) return;
          if (!parsed.pathname.startsWith(SITE_ROOT)) return;
          const rel = parsed.pathname.slice(SITE_ROOT.length).replace(/\/?index\.html$/i, "").replace(/^\/+|\/+$/g, "");
          const firstSeg = rel.split("/")[0] || "";
          if (!firstSeg || SPA_ROUTES.has(firstSeg)) {
            e.preventDefault();
            navigate((rel || "overview") + parsed.search);
          }
        } catch (_) {}
      });
      window.addEventListener("popstate", () => {
        _initialRoutePending = null;
        render();
      });
      window.addEventListener("hashchange", render);
      await render();
    } catch (err) {
      document.getElementById("app").innerHTML = `<div class="card">
        <h3 class="card-title">Failed to load telemetry ledger</h3>
        <p class="card-sub">${esc(err.message)}. Serve this folder over HTTP (for example <code>python3 -m harness site --serve</code>).</p>
      </div>`;
    }
  }

  boot();
})();
