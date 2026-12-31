/* Zero-dependency interactive SVG visualization engine for recipe-harness */

window.HarnessCharts = (function () {
  "use strict";

  const HW_COLORS = {
    "m5-256": "var(--c-m5)",
    "m5-512": "var(--c-m5-512)",
    "m5-512-x2": "#67e8f9",
    "rtx-5090": "var(--c-5090)",
    "dgx-spark-x4": "var(--c-spark-x4)",
    "dgx-spark-x2": "var(--c-spark)",
    "rtx-4090": "var(--c-4090)",
    "rtx-4080": "var(--c-4080)",
    "gb10-1x": "var(--c-gb10)",
    "cloud": "#f59e0b",
    "other": "var(--c-other)",
  };

  const HW_LABELS = {
    "m5-256": "M5 Ultra 256 GB",
    "m5-512": "M5 Ultra 512 GB",
    "m5-512-x2": "2x M5 Ultra 512 GB",
    "rtx-5090": "RTX 5090 32 GB",
    "dgx-spark-x4": "4x DGX Spark",
    "dgx-spark-x2": "2x DGX Spark (TP=2)",
    "rtx-4090": "RTX 4090 24 GB",
    "rtx-4080": "RTX 4080 SUPER",
    "gb10-1x": "1x GB10 128 GB",
    "cloud": "Cloud Reference",
    "other": "Other",
  };

  const SERIES_PALETTE = [
    "#38bdf8", "#34d399", "#fbbf24", "#e879f9",
    "#fb7185", "#a78bfa", "#fb923c", "#2dd4bf",
    "#60a5fa", "#facc15",
  ];

  const tooltipEl = () => document.getElementById("chart-tooltip");

  function esc(s) {
    return String(s ?? "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function showTooltip(evt, html) {
    const tt = tooltipEl();
    if (!tt) return;
    tt.innerHTML = html;
    tt.hidden = false;
    positionTooltip(evt);
  }

  function positionTooltip(evt) {
    const tt = tooltipEl();
    if (!tt || tt.hidden) return;
    const pad = 14;
    const w = tt.offsetWidth || 240;
    const h = tt.offsetHeight || 100;
    let x = evt.clientX + 16;
    let y = evt.clientY - 12;
    if (x + w + pad > window.innerWidth) x = evt.clientX - w - 16;
    if (y + h + pad > window.innerHeight) y = window.innerHeight - h - pad;
    if (y < pad) y = pad;
    if (x < pad) x = pad;
    tt.style.left = x + "px";
    tt.style.top = y + "px";
  }

  function hideTooltip() {
    const tt = tooltipEl();
    if (tt) tt.hidden = true;
  }

  function niceTicks(minVal, maxVal, count) {
    if (maxVal <= minVal) maxVal = minVal + 1;
    const span = maxVal - minVal;
    const rawStep = span / Math.max(2, count);
    const pow = Math.pow(10, Math.floor(Math.log10(rawStep)));
    const frac = rawStep / pow;
    let niceFrac = 1;
    if (frac <= 1.2) niceFrac = 1;
    else if (frac <= 2.4) niceFrac = 2;
    else if (frac <= 5.5) niceFrac = 5;
    else niceFrac = 10;
    const step = niceFrac * pow;
    const start = Math.floor(minVal / step) * step;
    const end = Math.ceil(maxVal / step) * step;
    const ticks = [];
    for (let v = start; v <= end + step * 0.001; v += step) {
      ticks.push(Number(v.toFixed(6)));
    }
    return { min: start, max: end, ticks };
  }

  function fmtNum(n, dec) {
    if (n === null || n === undefined || Number.isNaN(n)) return "-";
    const d = dec !== undefined ? dec : (Math.abs(n) >= 100 ? 0 : 1);
    return Number(n).toLocaleString("en-US", { minimumFractionDigits: d, maximumFractionDigits: d });
  }

  function hwColor(key) {
    return HW_COLORS[key] || HW_COLORS.other;
  }

  function hwLabel(key) {
    return HW_LABELS[key] || key;
  }

  /* 1. Daily Run Activity Stacked Histogram */
  function activityTimeline(container, activity) {
    if (!container || !activity || !activity.length) {
      if (container) container.innerHTML = `<p class="card-sub">No activity data available.</p>`;
      return;
    }
    const W = 720, H = 225;
    const pad = { l: 42, r: 16, t: 18, b: 34 };
    const cw = W - pad.l - pad.r;
    const ch = H - pad.t - pad.b;

    const baseHwOrder = ["m5-256", "m5-512", "m5-512-x2", "rtx-5090", "dgx-spark-x4", "dgx-spark-x2", "rtx-4090", "rtx-4080", "gb10-1x", "cloud", "other"];
    const extraHw = Array.from(new Set(activity.flatMap((d) => Object.keys(d.by_hw || {})))).filter((k) => !baseHwOrder.includes(k));
    const hwOrder = baseHwOrder.concat(extraHw);
    const maxTotal = Math.max(...activity.map((d) => d.total), 1);
    const yScale = niceTicks(0, maxTotal, 4);
    const barGap = 2.5;
    const barW = Math.max(4, (cw - barGap * (activity.length - 1)) / activity.length);

    let svg = `<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="Daily benchmark runs by hardware">`;

    // Y gridlines
    for (const tick of yScale.ticks) {
      const y = pad.t + ch - (tick / yScale.max) * ch;
      svg += `<line x1="${pad.l}" y1="${y}" x2="${W - pad.r}" y2="${y}" stroke="var(--border)" stroke-dasharray="3 3"/>`;
      svg += `<text x="${pad.l - 8}" y="${y + 4}" text-anchor="end" fill="var(--ink-muted)" font-family="var(--font-mono)" font-size="10.5">${tick}</text>`;
    }

    // Stacked bars
    activity.forEach((d, idx) => {
      const x = pad.l + idx * (barW + barGap);
      let acc = 0;
      for (const hk of hwOrder) {
        const cnt = d.by_hw[hk] || 0;
        if (!cnt) continue;
        const h = (cnt / yScale.max) * ch;
        const y = pad.t + ch - ((acc + cnt) / yScale.max) * ch;
        acc += cnt;
        svg += `<rect x="${x.toFixed(1)}" y="${y.toFixed(1)}" width="${barW.toFixed(1)}" height="${Math.max(1.5, h).toFixed(1)}" rx="2" fill="${hwColor(hk)}" opacity="0.9"/>`;
      }
      // Invisible hover strip for full day
      svg += `<rect class="act-hit" data-idx="${idx}" x="${(x - 1).toFixed(1)}" y="${pad.t}" width="${(barW + 2).toFixed(1)}" height="${ch}" fill="transparent" style="cursor:pointer"/>`;
    });

    // X date ticks (show ~6 evenly spaced labels)
    const step = Math.max(1, Math.ceil(activity.length / 6));
    activity.forEach((d, idx) => {
      if (idx % step === 0 || idx === activity.length - 1) {
        const x = pad.l + idx * (barW + barGap) + barW / 2;
        svg += `<text x="${x.toFixed(1)}" y="${H - 10}" text-anchor="middle" fill="var(--ink-muted)" font-family="var(--font-mono)" font-size="10.5">${d.date.slice(5)}</text>`;
      }
    });

    svg += `</svg>`;
    container.innerHTML = svg;

    container.querySelectorAll(".act-hit").forEach((el) => {
      el.addEventListener("mousemove", (evt) => {
        const d = activity[Number(el.dataset.idx)];
        const rows = Object.entries(d.by_hw)
          .sort((a, b) => b[1] - a[1])
          .map(([hk, cnt]) => `<div class="tt-row"><span>${esc(hwLabel(hk))}</span><strong>${cnt}</strong></div>`)
          .join("");
        showTooltip(evt, `<div class="tt-title">${esc(d.date)} (${d.total} runs)</div>${rows}`);
      });
      el.addEventListener("mouseleave", hideTooltip);
    });
  }

  /* 2D collision-free scatter label placer with subtle leader lines */
  function placeLabels(candidates, dots, bounds) {
    const dotBoxes = dots.map((d) => ({ x1: d.x - d.r - 2, y1: d.y - d.r - 2, x2: d.x + d.r + 2, y2: d.y + d.r + 2, id: d.id }));
    const labelBoxes = [];
    const placed = [];
    const charW = 6.2;
    const lblH = 12;

    function overlaps(b, ownId) {
      if (b.x1 < bounds.l || b.x2 > bounds.r || b.y1 < bounds.t || b.y2 > bounds.b) return true;
      for (const o of labelBoxes) {
        if (!(b.x2 < o.x1 || b.x1 > o.x2 || b.y2 < o.y1 || b.y1 > o.y2)) return true;
      }
      for (const o of dotBoxes) {
        if (o.id === ownId) continue;
        if (!(b.x2 < o.x1 || b.x1 > o.x2 || b.y2 < o.y1 || b.y1 > o.y2)) return true;
      }
      return false;
    }

    const offsets = [
      { dx: -10, dy: -11, anchor: "end" },
      { dx: 10, dy: -11, anchor: "start" },
      { dx: -11, dy: 16, anchor: "end" },
      { dx: 11, dy: 16, anchor: "start" },
      { dx: -13, dy: 4, anchor: "end" },
      { dx: 13, dy: 4, anchor: "start" },
      { dx: 0, dy: -15, anchor: "middle" },
      { dx: 0, dy: 21, anchor: "middle" },
      { dx: -14, dy: -24, anchor: "end" },
      { dx: 14, dy: -24, anchor: "start" },
      { dx: -14, dy: 28, anchor: "end" },
      { dx: 14, dy: 28, anchor: "start" },
      { dx: -18, dy: -34, anchor: "end" },
      { dx: -18, dy: 38, anchor: "end" },
    ];

    for (const c of candidates) {
      const w = c.text.length * charW + 6;
      let chosen = null;
      for (const o of offsets) {
        const lx = c.x + o.dx;
        const ly = c.y + o.dy;
        const x1 = o.anchor === "end" ? lx - w : o.anchor === "middle" ? lx - w / 2 : lx;
        const box = { x1: x1 - 2, y1: ly - lblH + 1, x2: x1 + w + 2, y2: ly + 3 };
        if (!overlaps(box, c.id)) {
          chosen = { lx, ly, anchor: o.anchor, box, cx: c.x, cy: c.y, text: c.text };
          break;
        }
      }
      if (chosen) {
        labelBoxes.push(chosen.box);
        placed.push(chosen);
      }
    }
    return placed;
  }

  function renderPlacedLabels(placed) {
    let out = "";
    for (const p of placed) {
      const dist = Math.hypot(p.lx - p.cx, p.ly - 4 - p.cy);
      if (dist > 15) {
        const tx = p.anchor === "end" ? p.lx + 3 : p.anchor === "start" ? p.lx - 3 : p.lx;
        out += `<line x1="${p.cx.toFixed(1)}" y1="${p.cy.toFixed(1)}" x2="${tx.toFixed(1)}" y2="${(p.ly - 3).toFixed(1)}" stroke="var(--ink-faint)" stroke-width="1" stroke-dasharray="2 2" opacity="0.7" pointer-events="none"/>`;
      }
      out += `<text x="${p.lx.toFixed(1)}" y="${p.ly.toFixed(1)}" text-anchor="${p.anchor}" fill="var(--ink)" font-family="var(--font-mono)" font-size="10.2" font-weight="600" pointer-events="none">${esc(p.text)}</text>`;
    }
    return out;
  }

  /* 2. Speed vs Quality Pareto Scatter Plot */
  function paretoScatter(container, points, opts) {
    if (!container) return;
    if (!points || !points.length) {
      container.innerHTML = `<p class="card-sub">No targets match both selected speed and quality metrics.</p>`;
      return;
    }
    const W = 740, H = 375;
    const pad = { l: 54, r: 28, t: 28, b: 46 };
    const cw = W - pad.l - pad.r;
    const ch = H - pad.t - pad.b;

    const maxX = Math.max(...points.map((p) => p.x)) * 1.1;
    const minYRaw = Math.min(...points.map((p) => p.y));
    const minY = Math.max(0, Math.floor((minYRaw - 4) / 5) * 5);
    const maxY = 100;

    const xScale = niceTicks(0, maxX, 5);
    const yScale = niceTicks(minY, maxY, 5);
    const sx = (v) => pad.l + (v / xScale.max) * cw;
    const sy = (v) => pad.t + ch - ((v - yScale.min) / (yScale.max - yScale.min)) * ch;

    // Compute upper-right Pareto frontier (higher speed X and higher quality Y dominate)
    const sorted = [...points].sort((a, b) => b.x - a.x || b.y - a.y);
    const frontier = [];
    let bestY = -Infinity;
    for (const p of sorted) {
      if (p.y > bestY) {
        frontier.push(p);
        bestY = p.y;
      }
    }
    frontier.sort((a, b) => a.x - b.x);
    const frontierIds = new Set(frontier.map((p) => p.target));

    let svg = `<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="Speed vs Quality Pareto frontier">`;

    // Gridlines
    for (const t of yScale.ticks) {
      const y = sy(t);
      svg += `<line x1="${pad.l}" y1="${y}" x2="${W - pad.r}" y2="${y}" stroke="var(--border)" stroke-dasharray="3 3"/>`;
      svg += `<text x="${pad.l - 9}" y="${y + 4}" text-anchor="end" fill="var(--ink-muted)" font-family="var(--font-mono)" font-size="11">${t}%</text>`;
    }
    for (const t of xScale.ticks) {
      const x = sx(t);
      svg += `<line x1="${x}" y1="${pad.t}" x2="${x}" y2="${pad.t + ch}" stroke="var(--border)" stroke-dasharray="3 3"/>`;
      svg += `<text x="${x}" y="${pad.t + ch + 18}" text-anchor="middle" fill="var(--ink-muted)" font-family="var(--font-mono)" font-size="11">${t}</text>`;
    }

    // Axis titles
    svg += `<text x="${pad.l + cw / 2}" y="${H - 6}" text-anchor="middle" fill="var(--ink-muted)" font-size="11.5" font-weight="600">${esc(opts.xLabel || "Decode tok/s")}</text>`;
    svg += `<text x="15" y="${pad.t + ch / 2}" text-anchor="middle" fill="var(--ink-muted)" font-size="11.5" font-weight="600" transform="rotate(-90 15 ${pad.t + ch / 2})">${esc(opts.yLabel || "Quality %")}</text>`;

    // Pareto frontier polyline
    if (frontier.length >= 2) {
      const ptsStr = frontier.map((p) => `${sx(p.x).toFixed(1)},${sy(p.y).toFixed(1)}`).join(" ");
      svg += `<polyline points="${ptsStr}" fill="none" stroke="var(--accent)" stroke-width="1.8" stroke-dasharray="5 4" opacity="0.72"/>`;
    }

    // Points
    const dotCoords = [];
    points.forEach((p, idx) => {
      const cx = sx(p.x);
      const cy = sy(p.y);
      const isF = frontierIds.has(p.target);
      const r = isF ? 6.8 : 5.2;
      dotCoords.push({ x: cx, y: cy, r, id: p.target });
      svg += `<circle class="pt-dot" data-idx="${idx}" cx="${cx.toFixed(1)}" cy="${cy.toFixed(1)}" r="${r}" fill="${hwColor(p.hw_key)}" stroke="var(--bg-card)" stroke-width="${isF ? 2.2 : 1.4}" opacity="${isF ? 1 : 0.84}" style="cursor:pointer"/>`;
    });

    // Collision-free labels for Pareto frontier targets using concise target IDs
    const cands = frontier.map((p) => ({
      id: p.target,
      x: sx(p.x),
      y: sy(p.y),
      text: p.shortLabel || p.target,
    }));
    const placed = placeLabels(cands, dotCoords, { l: pad.l + 4, r: W - pad.r - 4, t: pad.t + 4, b: pad.t + ch - 4 });
    svg += renderPlacedLabels(placed);

    svg += `</svg>`;
    container.innerHTML = svg;

    container.querySelectorAll(".pt-dot").forEach((dot) => {
      const p = points[Number(dot.dataset.idx)];
      dot.addEventListener("mousemove", (evt) => {
        const isF = frontierIds.has(p.target);
        showTooltip(
          evt,
          `<div class="tt-title">${esc(p.label)}</div>
           <div class="tt-row"><span>Hardware</span><strong>${esc(p.hw_short)}</strong></div>
           <div class="tt-row"><span>${esc(opts.xShort || "Speed")}</span><strong>${fmtNum(p.x, 1)} tok/s</strong></div>
           <div class="tt-row"><span>${esc(opts.yShort || "Quality")}</span><strong>${fmtNum(p.y, 1)}%${p.yDetail ? " (" + esc(p.yDetail) + ")" : ""}</strong></div>
           ${isF ? `<div class="tt-row"><span>Status</span><strong style="color:var(--accent)">Pareto frontier</strong></div>` : ""}
           <div style="margin-top:5px;font-size:11px;color:var(--ink-muted)">Click to open target dossier</div>`
        );
      });
      dot.addEventListener("mouseleave", hideTooltip);
      dot.addEventListener("click", () => {
        hideTooltip();
        if (opts.onSelect) opts.onSelect(p.target);
      });
    });
  }

  /* 3. Multi-Stream Concurrency Scaling Line Chart */
  function scalingCurves(container, series, opts) {
    if (!container) return;
    if (!series || !series.length) {
      container.innerHTML = `<p class="card-sub">Select one or more multi-stream targets to plot concurrency scaling.</p>`;
      return;
    }
    const W = 760, H = 340;
    const pad = { l: 58, r: 26, t: 22, b: 44 };
    const cw = W - pad.l - pad.r;
    const ch = H - pad.t - pad.b;

    const allCs = Array.from(new Set(series.flatMap((s) => s.points.map((p) => p.c)))).sort((a, b) => a - b);
    const allYs = series.flatMap((s) => s.points.map((p) => p.y)).filter((v) => v !== null && v !== undefined);
    if (!allCs.length || !allYs.length) {
      container.innerHTML = `<p class="card-sub">No concurrency points for the selected metric.</p>`;
      return;
    }

    const yScale = niceTicks(0, Math.max(...allYs) * 1.08, 5);
    const sx = (c) => {
      if (allCs.length === 1) return pad.l + cw / 2;
      const idx = allCs.indexOf(c);
      return pad.l + (idx / (allCs.length - 1)) * cw;
    };
    const sy = (v) => pad.t + ch - (v / yScale.max) * ch;

    let svg = `<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="Concurrency scaling chart">`;

    for (const t of yScale.ticks) {
      const y = sy(t);
      svg += `<line x1="${pad.l}" y1="${y}" x2="${W - pad.r}" y2="${y}" stroke="var(--border)" stroke-dasharray="3 3"/>`;
      svg += `<text x="${pad.l - 9}" y="${y + 4}" text-anchor="end" fill="var(--ink-muted)" font-family="var(--font-mono)" font-size="11">${fmtNum(t, opts.dec ?? 0)}</text>`;
    }

    allCs.forEach((c) => {
      const x = sx(c);
      svg += `<line x1="${x}" y1="${pad.t}" x2="${x}" y2="${pad.t + ch}" stroke="var(--border)" stroke-dasharray="2 4" opacity="0.6"/>`;
      svg += `<text x="${x}" y="${pad.t + ch + 18}" text-anchor="middle" fill="var(--ink-muted)" font-family="var(--font-mono)" font-size="11">c=${c}</text>`;
    });

    svg += `<text x="${pad.l + cw / 2}" y="${H - 6}" text-anchor="middle" fill="var(--ink-muted)" font-size="11.5" font-weight="600">Concurrent Streams</text>`;
    svg += `<text x="15" y="${pad.t + ch / 2}" text-anchor="middle" fill="var(--ink-muted)" font-size="11.5" font-weight="600" transform="rotate(-90 15 ${pad.t + ch / 2})">${esc(opts.yLabel || "tok/s")}</text>`;

    series.forEach((s, si) => {
      const col = s.color || SERIES_PALETTE[si % SERIES_PALETTE.length];
      const pts = s.points.filter((p) => p.y !== null && p.y !== undefined);
      if (pts.length >= 2) {
        const d = pts.map((p) => `${sx(p.c).toFixed(1)},${sy(p.y).toFixed(1)}`).join(" ");
        svg += `<polyline points="${d}" fill="none" stroke="${col}" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/>`;
      }
      pts.forEach((p, pi) => {
        svg += `<circle class="sc-dot" data-si="${si}" data-pi="${pi}" cx="${sx(p.c).toFixed(1)}" cy="${sy(p.y).toFixed(1)}" r="4.8" fill="${col}" stroke="var(--bg-card)" stroke-width="1.8" style="cursor:pointer"/>`;
      });
    });

    svg += `</svg>`;
    container.innerHTML = svg;

    container.querySelectorAll(".sc-dot").forEach((el) => {
      const s = series[Number(el.dataset.si)];
      const pts = s.points.filter((p) => p.y !== null && p.y !== undefined);
      const p = pts[Number(el.dataset.pi)];
      el.addEventListener("mousemove", (evt) => {
        showTooltip(
          evt,
          `<div class="tt-title">${esc(s.label)}</div>
           <div class="tt-row"><span>Streams</span><strong>c=${p.c}</strong></div>
           <div class="tt-row"><span>${esc(opts.yLabel || "Value")}</span><strong>${fmtNum(p.y, opts.dec ?? 1)} ${esc(opts.unit || "")}</strong></div>
           ${p.extra ? `<div class="tt-row"><span>Detail</span><strong>${esc(p.extra)}</strong></div>` : ""}`
        );
      });
      el.addEventListener("mouseleave", hideTooltip);
      if (opts.onSelect && s.target) {
        el.addEventListener("click", () => {
          hideTooltip();
          opts.onSelect(s.target);
        });
      }
    });
  }

  /* 4. Cold Prefill Log-Scale Curve (2k -> 245k tokens) */
  function prefillCurves(container, series, opts) {
    if (!container) return;
    if (!series || !series.length) {
      container.innerHTML = `<p class="card-sub">No prefill curves available for this selection.</p>`;
      return;
    }
    const W = 760, H = 350;
    const pad = { l: 62, r: 26, t: 22, b: 44 };
    const cw = W - pad.l - pad.r;
    const ch = H - pad.t - pad.b;

    const allPts = series.flatMap((s) => s.points);
    const minTok = Math.min(...allPts.map((p) => p.tokens), 1800);
    const maxTok = Math.max(...allPts.map((p) => p.tokens), 140000);
    const logMin = Math.log2(minTok * 0.85);
    const logMax = Math.log2(maxTok * 1.12);
    const maxY = Math.max(...allPts.map((p) => p.tps)) * 1.08;
    const yScale = niceTicks(0, maxY, 5);

    const sx = (tok) => pad.l + ((Math.log2(tok) - logMin) / (logMax - logMin)) * cw;
    const sy = (tps) => pad.t + ch - (tps / yScale.max) * ch;

    const xTicks = [2048, 4096, 8192, 16384, 32768, 65536, 131072, 262144].filter(
      (t) => t >= minTok * 0.8 && t <= maxTok * 1.15
    );

    let svg = `<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="Cold prefill throughput by prompt length">`;

    for (const t of yScale.ticks) {
      const y = sy(t);
      svg += `<line x1="${pad.l}" y1="${y}" x2="${W - pad.r}" y2="${y}" stroke="var(--border)" stroke-dasharray="3 3"/>`;
      svg += `<text x="${pad.l - 9}" y="${y + 4}" text-anchor="end" fill="var(--ink-muted)" font-family="var(--font-mono)" font-size="11">${fmtNum(t, 0)}</text>`;
    }
    for (const tk of xTicks) {
      const x = sx(tk);
      svg += `<line x1="${x}" y1="${pad.t}" x2="${x}" y2="${pad.t + ch}" stroke="var(--border)" stroke-dasharray="2 4" opacity="0.6"/>`;
      svg += `<text x="${x}" y="${pad.t + ch + 18}" text-anchor="middle" fill="var(--ink-muted)" font-family="var(--font-mono)" font-size="11">${Math.round(tk / 1024)}k</text>`;
    }

    svg += `<text x="${pad.l + cw / 2}" y="${H - 6}" text-anchor="middle" fill="var(--ink-muted)" font-size="11.5" font-weight="600">Cold Prompt Length (tokens, log scale)</text>`;
    svg += `<text x="15" y="${pad.t + ch / 2}" text-anchor="middle" fill="var(--ink-muted)" font-size="11.5" font-weight="600" transform="rotate(-90 15 ${pad.t + ch / 2})">Prefill Throughput (tok/s)</text>`;

    series.forEach((s, si) => {
      const col = s.color || SERIES_PALETTE[si % SERIES_PALETTE.length];
      if (s.points.length >= 2) {
        const d = s.points.map((p) => `${sx(p.tokens).toFixed(1)},${sy(p.tps).toFixed(1)}`).join(" ");
        svg += `<polyline points="${d}" fill="none" stroke="${col}" stroke-width="2.3" stroke-linejoin="round" stroke-linecap="round"/>`;
      }
      s.points.forEach((p, pi) => {
        svg += `<circle class="pf-dot" data-si="${si}" data-pi="${pi}" cx="${sx(p.tokens).toFixed(1)}" cy="${sy(p.tps).toFixed(1)}" r="4.8" fill="${col}" stroke="var(--bg-card)" stroke-width="1.8" style="cursor:pointer"/>`;
      });
    });

    svg += `</svg>`;
    container.innerHTML = svg;

    container.querySelectorAll(".pf-dot").forEach((el) => {
      const s = series[Number(el.dataset.si)];
      const p = s.points[Number(el.dataset.pi)];
      el.addEventListener("mousemove", (evt) => {
        showTooltip(
          evt,
          `<div class="tt-title">${esc(s.label)}</div>
           <div class="tt-row"><span>Prompt tokens</span><strong>${p.tokens.toLocaleString()}</strong></div>
           <div class="tt-row"><span>Prefill speed</span><strong>${fmtNum(p.tps, 1)} tok/s</strong></div>
           <div class="tt-row"><span>Time to first token</span><strong>${fmtNum(p.seconds, 2)} s</strong></div>`
        );
      });
      el.addEventListener("mouseleave", hideTooltip);
      if (opts && opts.onSelect && s.target) {
        el.addEventListener("click", () => {
          hideTooltip();
          opts.onSelect(s.target);
        });
      }
    });
  }

  /* 5. Speculative Decoding Efficiency Scatter (Accept % vs Tokens/Round) */
  function speculativeScatter(container, items, opts) {
    if (!container) return;
    if (!items || !items.length) {
      container.innerHTML = `<p class="card-sub">No engine-round speculative data available.</p>`;
      return;
    }
    const W = 740, H = 350;
    const pad = { l: 54, r: 28, t: 24, b: 44 };
    const cw = W - pad.l - pad.r;
    const ch = H - pad.t - pad.b;

    const xScale = niceTicks(0, 100, 5);
    const maxY = Math.max(...items.map((d) => d.tokens_a_round)) * 1.12;
    const yScale = niceTicks(1, maxY, 5);
    const sx = (v) => pad.l + (v / xScale.max) * cw;
    const sy = (v) => pad.t + ch - ((v - yScale.min) / (yScale.max - yScale.min)) * ch;

    let svg = `<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="Speculative decoding efficiency">`;

    for (const t of yScale.ticks) {
      const y = sy(t);
      svg += `<line x1="${pad.l}" y1="${y}" x2="${W - pad.r}" y2="${y}" stroke="var(--border)" stroke-dasharray="3 3"/>`;
      svg += `<text x="${pad.l - 9}" y="${y + 4}" text-anchor="end" fill="var(--ink-muted)" font-family="var(--font-mono)" font-size="11">${fmtNum(t, 1)}</text>`;
    }
    for (const t of xScale.ticks) {
      const x = sx(t);
      svg += `<line x1="${x}" y1="${pad.t}" x2="${x}" y2="${pad.t + ch}" stroke="var(--border)" stroke-dasharray="3 3"/>`;
      svg += `<text x="${x}" y="${pad.t + ch + 18}" text-anchor="middle" fill="var(--ink-muted)" font-family="var(--font-mono)" font-size="11">${t}%</text>`;
    }

    svg += `<text x="${pad.l + cw / 2}" y="${H - 6}" text-anchor="middle" fill="var(--ink-muted)" font-size="11.5" font-weight="600">Draft Acceptance Rate (%)</text>`;
    svg += `<text x="15" y="${pad.t + ch / 2}" text-anchor="middle" fill="var(--ink-muted)" font-size="11.5" font-weight="600" transform="rotate(-90 15 ${pad.t + ch / 2})">Tokens Accepted per Round (1 stream)</text>`;

    const dotCoords = [];
    items.forEach((d, idx) => {
      const cx = sx(d.accept_pct);
      const cy = sy(d.tokens_a_round);
      const radius = d.c1_tps ? Math.max(5.5, Math.min(13, Math.sqrt(d.c1_tps) * 0.65)) : 7;
      dotCoords.push({ x: cx, y: cy, r: radius, id: d.target });
      svg += `<circle class="sp-dot" data-idx="${idx}" cx="${cx.toFixed(1)}" cy="${cy.toFixed(1)}" r="${radius.toFixed(1)}" fill="${hwColor(d.hw_key)}" fill-opacity="0.82" stroke="var(--bg-card)" stroke-width="1.8" style="cursor:pointer"/>`;
    });

    // Collision-free labels for top 5 tokens/round leaders
    const top = [...items].sort((a, b) => b.tokens_a_round - a.tokens_a_round).slice(0, 5);
    const cands = top.map((d) => ({ id: d.target, x: sx(d.accept_pct), y: sy(d.tokens_a_round), text: d.shortLabel }));
    const placed = placeLabels(cands, dotCoords, { l: pad.l + 4, r: W - pad.r - 4, t: pad.t + 4, b: pad.t + ch - 4 });
    svg += renderPlacedLabels(placed);

    svg += `</svg>`;
    container.innerHTML = svg;

    container.querySelectorAll(".sp-dot").forEach((el) => {
      const d = items[Number(el.dataset.idx)];
      el.addEventListener("mousemove", (evt) => {
        showTooltip(
          evt,
          `<div class="tt-title">${esc(d.label)}</div>
           <div class="tt-row"><span>Hardware</span><strong>${esc(d.hw_short)}</strong></div>
           <div class="tt-row"><span>Tokens / round</span><strong>${fmtNum(d.tokens_a_round, 2)}</strong></div>
           <div class="tt-row"><span>Draft acceptance</span><strong>${fmtNum(d.accept_pct, 1)}%</strong></div>
           <div class="tt-row"><span>Drafts proposed / round</span><strong>${fmtNum(d.drafts_a_round, 2)}</strong></div>
           <div class="tt-row"><span>Wall time / round</span><strong>${fmtNum(d.ms_a_round, 1)} ms</strong></div>
           ${d.c1_tps ? `<div class="tt-row"><span>1-stream code decode</span><strong>${fmtNum(d.c1_tps, 1)} tok/s</strong></div>` : ""}`
        );
      });
      el.addEventListener("mouseleave", hideTooltip);
      if (opts && opts.onSelect) {
        el.addEventListener("click", () => {
          hideTooltip();
          opts.onSelect(d.target);
        });
      }
    });
  }

  /* 6. Sleek Horizontal Ranked Bar Chart */
  function horizontalBars(container, rows, opts) {
    if (!container) return;
    if (!rows || !rows.length) {
      container.innerHTML = `<p class="card-sub">No data for this chart.</p>`;
      return;
    }
    const labelW = opts.labelW || 215;
    const rightW = opts.rightW || 115;
    const rowH = opts.rowH || 30;
    const W = opts.width || 720;
    const H = rows.length * rowH + 16;
    const barMaxW = W - labelW - rightW;
    const maxVal = Math.max(...rows.map((r) => r.value || 0), 1);

    let svg = `<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="${esc(opts.ariaLabel || "Ranked bar chart")}">`;
    rows.forEach((r, idx) => {
      const y = 8 + idx * rowH;
      const bw = Math.max(3, ((r.value || 0) / maxVal) * barMaxW);
      const col = r.color || hwColor(r.hw_key);
      const label = r.label.length > 30 ? r.label.slice(0, 29) + "..." : r.label;
      svg += `<g class="hb-row" data-idx="${idx}" style="${r.target ? "cursor:pointer" : ""}">`;
      svg += `<text x="${labelW - 10}" y="${y + 17}" text-anchor="end" fill="var(--ink-2)" font-size="12" font-weight="500">${esc(label)}</text>`;
      svg += `<rect x="${labelW}" y="${y + 5}" width="${barMaxW}" height="16" rx="4" fill="var(--bg-subtle)"/>`;
      svg += `<rect x="${labelW}" y="${y + 5}" width="${bw.toFixed(1)}" height="16" rx="4" fill="${col}" opacity="0.9"/>`;
      svg += `<text x="${labelW + bw + 8}" y="${y + 17}" fill="var(--ink)" font-family="var(--font-mono)" font-size="11.5" font-weight="600">${esc(r.valueText || fmtNum(r.value, 1))}</text>`;
      if (r.deltaText) {
        svg += `<text x="${W - 4}" y="${y + 17}" text-anchor="end" fill="${r.deltaColor || "var(--ink-muted)"}" font-family="var(--font-mono)" font-size="11" font-weight="600">${esc(r.deltaText)}</text>`;
      }
      svg += `</g>`;
    });
    svg += `</svg>`;
    container.innerHTML = svg;

    container.querySelectorAll(".hb-row").forEach((el) => {
      const r = rows[Number(el.dataset.idx)];
      el.addEventListener("mousemove", (evt) => {
        if (!r.tooltip) return;
        showTooltip(evt, r.tooltip);
      });
      el.addEventListener("mouseleave", hideTooltip);
      if (r.target && opts.onSelect) {
        el.addEventListener("click", () => {
          hideTooltip();
          opts.onSelect(r.target);
        });
      }
    });
  }

  /* 7. Longitudinal Performance Trend Chart (Target Dossier) */
  function targetTrend(container, trend, opts) {
    if (!container) return;
    if (!trend || trend.length < 2) {
      container.innerHTML = `<p class="card-sub">Single measurement recorded; trend line appears once multiple runs exist.</p>`;
      return;
    }
    const W = 740, H = 220;
    const pad = { l: 54, r: 22, t: 18, b: 36 };
    const cw = W - pad.l - pad.r;
    const ch = H - pad.t - pad.b;

    const vals = trend.map((d) => d.val);
    const minV = Math.min(...vals);
    const maxV = Math.max(...vals);
    const span = Math.max(maxV - minV, maxV * 0.12, 1);
    const yScale = niceTicks(Math.max(0, minV - span * 0.2), maxV + span * 0.15, 4);

    const sx = (i) => pad.l + (i / (trend.length - 1)) * cw;
    const sy = (v) => pad.t + ch - ((v - yScale.min) / (yScale.max - yScale.min)) * ch;
    const col = opts.color || "var(--accent)";

    const linePts = trend.map((d, i) => `${sx(i).toFixed(1)},${sy(d.val).toFixed(1)}`).join(" ");
    const areaPts = `${pad.l},${pad.t + ch} ${linePts} ${sx(trend.length - 1).toFixed(1)},${pad.t + ch}`;

    let svg = `<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="Historical performance trend">`;
    svg += `<defs><linearGradient id="trGrad" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="${col}" stop-opacity="0.28"/><stop offset="100%" stop-color="${col}" stop-opacity="0.01"/></linearGradient></defs>`;

    for (const t of yScale.ticks) {
      const y = sy(t);
      svg += `<line x1="${pad.l}" y1="${y}" x2="${W - pad.r}" y2="${y}" stroke="var(--border)" stroke-dasharray="3 3"/>`;
      svg += `<text x="${pad.l - 8}" y="${y + 4}" text-anchor="end" fill="var(--ink-muted)" font-family="var(--font-mono)" font-size="10.5">${fmtNum(t, 0)}</text>`;
    }

    svg += `<polygon points="${areaPts}" fill="url(#trGrad)"/>`;
    svg += `<polyline points="${linePts}" fill="none" stroke="${col}" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round"/>`;

    trend.forEach((d, i) => {
      svg += `<circle class="tr-dot" data-idx="${i}" cx="${sx(i).toFixed(1)}" cy="${sy(d.val).toFixed(1)}" r="${trend.length > 40 ? 3.2 : 4.2}" fill="${col}" stroke="var(--bg-card)" stroke-width="1.5" style="cursor:pointer"/>`;
    });

    // Smart non-repeating X-axis tick labels (use HH:MM when span is <= 2 distinct days; anchor ends safely)
    const uniqueDays = new Set(trend.map((d) => (d.date || "").slice(0, 10)).filter(Boolean));
    const useTime = uniqueDays.size <= 2;
    const minGap = useTime ? 112 : 76;
    const step = Math.max(1, Math.ceil(trend.length / 5));
    const endX = sx(trend.length - 1);
    let lastLbl = "";
    let lastX = -999;
    trend.forEach((d, i) => {
      if (i % step === 0 || i === trend.length - 1) {
        const x = sx(i);
        const isLast = i === trend.length - 1;
        if (!isLast && (x - lastX < minGap || endX - x < minGap)) return;
        const raw = d.date || "";
        const lbl = useTime && raw.length >= 16 ? raw.slice(5, 16) : raw.slice(5, 10);
        if (lbl === lastLbl) return;
        lastLbl = lbl;
        lastX = x;
        const anchor = i === 0 ? "start" : isLast ? "end" : "middle";
        svg += `<text x="${x.toFixed(1)}" y="${H - 10}" text-anchor="${anchor}" fill="var(--ink-muted)" font-family="var(--font-mono)" font-size="10.5">${esc(lbl)}</text>`;
      }
    });

    svg += `</svg>`;
    container.innerHTML = svg;

    container.querySelectorAll(".tr-dot").forEach((el) => {
      const d = trend[Number(el.dataset.idx)];
      el.addEventListener("mousemove", (evt) => {
        showTooltip(
          evt,
          `<div class="tt-title">${esc(d.date || d.run)}</div>
           <div class="tt-row"><span>Run</span><strong>${esc(d.run)}</strong></div>
           <div class="tt-row"><span>Plan</span><strong>${esc(d.plan || "-")}</strong></div>
           <div class="tt-row"><span>Measured</span><strong>${fmtNum(d.val, 1)} ${esc(d.unit || "")}</strong></div>
           ${d.peak && d.peak !== d.val ? `<div class="tt-row"><span>Peak aggregate</span><strong>${fmtNum(d.peak, 1)} tok/s</strong></div>` : ""}
           ${d.commit ? `<div class="tt-row"><span>Commit</span><strong>${esc(d.commit)}</strong></div>` : ""}`
        );
      });
      el.addEventListener("mouseleave", hideTooltip);
    });
  }

  /* 8. Grouped Phase Comparison Bars (Comparator) */
  function comparePhaseBars(container, targets, opts) {
    if (!container) return;
    const phases = ["prose", "code", "structured", "list"];
    const mode = (opts && opts.mode) || "c1";
    const W = 740, H = 290;
    const pad = { l: 54, r: 22, t: 22, b: 42 };
    const cw = W - pad.l - pad.r;
    const ch = H - pad.t - pad.b;

    const getVal = (t, p) => {
      if (!t.ruler) return null;
      const row = mode === "peak" ? t.ruler.top : t.ruler.c1;
      return row ? (row[p] ?? null) : null;
    };

    const allVals = targets.flatMap((t) => phases.map((p) => getVal(t, p))).filter((v) => v !== null);
    if (!allVals.length) {
      container.innerHTML = `<p class="card-sub">Selected targets do not have standard prose/code/structured/list ruler cells.</p>`;
      return;
    }

    const yScale = niceTicks(0, Math.max(...allVals) * 1.12, 5);
    const sy = (v) => pad.t + ch - (v / yScale.max) * ch;
    const groupW = cw / phases.length;
    const innerW = groupW * 0.74;
    const barW = Math.min(40, (innerW - (targets.length - 1) * 5) / targets.length);

    let svg = `<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="Phase throughput comparison">`;
    for (const tk of yScale.ticks) {
      const y = sy(tk);
      svg += `<line x1="${pad.l}" y1="${y}" x2="${W - pad.r}" y2="${y}" stroke="var(--border)" stroke-dasharray="3 3"/>`;
      svg += `<text x="${pad.l - 9}" y="${y + 4}" text-anchor="end" fill="var(--ink-muted)" font-family="var(--font-mono)" font-size="11">${fmtNum(tk, 0)}</text>`;
    }

    phases.forEach((p, pi) => {
      const gx = pad.l + pi * groupW + groupW / 2;
      const totalBarsW = targets.length * barW + (targets.length - 1) * 5;
      const startX = gx - totalBarsW / 2;
      targets.forEach((t, ti) => {
        const v = getVal(t, p);
        if (v === null) return;
        const bx = startX + ti * (barW + 5);
        const by = sy(v);
        const bh = pad.t + ch - by;
        const col = SERIES_PALETTE[ti % SERIES_PALETTE.length];
        svg += `<rect class="cmp-bar" data-ti="${ti}" data-p="${p}" data-v="${v}" x="${bx.toFixed(1)}" y="${by.toFixed(1)}" width="${barW.toFixed(1)}" height="${Math.max(2, bh).toFixed(1)}" rx="4" fill="${col}" opacity="0.92" style="cursor:pointer"/>`;
        svg += `<text x="${(bx + barW / 2).toFixed(1)}" y="${(by - 5).toFixed(1)}" text-anchor="middle" fill="var(--ink)" font-family="var(--font-mono)" font-size="10.5" font-weight="600">${fmtNum(v, 0)}</text>`;
      });
      svg += `<text x="${gx.toFixed(1)}" y="${pad.t + ch + 22}" text-anchor="middle" fill="var(--ink-2)" font-family="var(--font-mono)" font-size="12" font-weight="600">${p}</text>`;
    });

    svg += `</svg>`;
    container.innerHTML = svg;

    container.querySelectorAll(".cmp-bar").forEach((el) => {
      const t = targets[Number(el.dataset.ti)];
      const p = el.dataset.p;
      const v = Number(el.dataset.v);
      el.addEventListener("mousemove", (evt) => {
        showTooltip(
          evt,
          `<div class="tt-title">${esc(t.model_name)}</div>
           <div class="tt-row"><span>Phase</span><strong>${esc(p)}</strong></div>
           <div class="tt-row"><span>Throughput</span><strong>${fmtNum(v, 1)} tok/s</strong></div>
           <div class="tt-row"><span>Hardware</span><strong>${esc(t.hw_short)}</strong></div>`
        );
      });
      el.addEventListener("mouseleave", hideTooltip);
    });
  }

  return {
    HW_COLORS,
    HW_LABELS,
    SERIES_PALETTE,
    hwColor,
    hwLabel,
    fmtNum,
    esc,
    showTooltip,
    hideTooltip,
    activityTimeline,
    paretoScatter,
    scalingCurves,
    prefillCurves,
    speculativeScatter,
    horizontalBars,
    targetTrend,
    comparePhaseBars,
  };
})();
