// Draws Hurricane Path Practice sets into the page. The logic is in hurricane-gen.js.
import {
  REGIONS, NAMES, SCALE, parts, fmtDM, fmtTool, fmtDec, toDecimal, spinWay, describeMove,
} from "./hurricane-gen.js";

let uid = 0;
const cap = (s) => s[0].toUpperCase() + s.slice(1);
const blank = (w = "6em") => `<span class="hp-blank" style="min-width:${w}"></span>`;

// ---- maps: black and white, equal degrees across and up, ticks every 10 minutes ----
export function mapSVG({ win, land, eye, points = [], predicted = [], numbered = true }) {
  const id = `hp${++uid}`;
  const L = 58, T = 12, B = 38, R = 14, P = 470;
  const W = L + P + R, H = T + P + B;
  const span = win.span;
  const S = P / span;
  const x = (lonMin) => L + ((lonMin - win.lon0) / 60) * S;
  const y = (latMin) => T + ((win.lat1 - latMin) / 60) * S;
  let s = `<svg class="hp-map" viewBox="0 0 ${W} ${H}" xmlns="http://www.w3.org/2000/svg" font-family="Helvetica,Arial,sans-serif" role="img" aria-label="A map with a grid of latitude and longitude">`;
  s += `<defs><clipPath id="${id}"><rect x="${L}" y="${T}" width="${P}" height="${P}"/></clipPath></defs>`;
  s += `<rect x="${L}" y="${T}" width="${P}" height="${P}" fill="#fff"/>`;
  // Coastlines (Natural Earth, public domain), thinned so a class set stays light.
  if (land) {
    const lon0 = win.lon0 / 60 - 1, lon1 = win.lon1 / 60 + 1, lat0 = win.lat0 / 60 - 1, lat1 = win.lat1 / 60 + 1;
    let d = "";
    for (const poly of land) {
      let mnx = 1e9, mxx = -1e9, mny = 1e9, mxy = -1e9;
      for (let i = 0; i < poly.length; i += 2) {
        if (poly[i] < mnx) mnx = poly[i]; if (poly[i] > mxx) mxx = poly[i];
        if (poly[i + 1] < mny) mny = poly[i + 1]; if (poly[i + 1] > mxy) mxy = poly[i + 1];
      }
      if (mxx < lon0 || mnx > lon1 || mxy < lat0 || mny > lat1) continue;
      let px = null, py = null, seg = "", n = 0;
      for (let i = 0; i < poly.length; i += 2) {
        const X = x(poly[i] * 60), Y = y(poly[i + 1] * 60);
        if (px !== null && Math.abs(X - px) < 1.2 && Math.abs(Y - py) < 1.2) continue;
        seg += (n === 0 ? "M" : "L") + X.toFixed(1) + " " + Y.toFixed(1);
        px = X; py = Y; n++;
      }
      if (n > 2) d += seg + "Z";
    }
    if (d) s += `<g clip-path="url(#${id})"><path d="${d}" fill="#dcdcdc" stroke="#555" stroke-width="1.2" stroke-linejoin="round"/></g>`;
  }
  // Grid: a line every degree, labeled; a tick every 10 minutes.
  for (let k = 0; k <= span; k++) {
    const lonMin = win.lon0 + k * 60, latMin = win.lat0 + k * 60;
    const gx = x(lonMin), gy = y(latMin);
    s += `<line x1="${gx}" y1="${T}" x2="${gx}" y2="${T + P}" stroke="#666" stroke-width="1"/>`;
    s += `<line x1="${L}" y1="${gy}" x2="${L + P}" y2="${gy}" stroke="#666" stroke-width="1"/>`;
    const lp = parts(lonMin, "lon"), ap = parts(latMin, "lat");
    s += `<text x="${gx}" y="${T + P + 18}" font-size="13" font-weight="700" text-anchor="middle">${lp.deg}°${lp.hemi}</text>`;
    s += `<text x="${L - 7}" y="${gy + 4.5}" font-size="13" font-weight="700" text-anchor="end">${ap.deg}°${ap.hemi}</text>`;
    if (k < span) {
      for (let m = 1; m < 6; m++) {
        const len = m === 3 ? 11 : 6;
        const tx = x(lonMin + m * 10), ty = y(latMin + m * 10);
        s += `<line x1="${tx}" y1="${T + P}" x2="${tx}" y2="${T + P - len}" stroke="#222" stroke-width="1.5"/>`;
        s += `<line x1="${L}" y1="${ty}" x2="${L + len}" y2="${ty}" stroke="#222" stroke-width="1.5"/>`;
        s += `<line x1="${tx}" y1="${T + P}" x2="${tx}" y2="${T + P + 5}" stroke="#222" stroke-width="1.5"/>`;
        s += `<line x1="${L}" y1="${ty}" x2="${L - 5}" y2="${ty}" stroke="#222" stroke-width="1.5"/>`;
      }
    }
  }
  s += `<rect x="${L}" y="${T}" width="${P}" height="${P}" fill="none" stroke="#111" stroke-width="2"/>`;
  // Track: solid through the readings, dashed through the guesses.
  if (points.length > 1) {
    s += `<polyline points="${points.map((p) => `${x(p.lonMin).toFixed(1)},${y(p.latMin).toFixed(1)}`).join(" ")}" fill="none" stroke="#111" stroke-width="2.5"/>`;
  }
  if (predicted.length) {
    const seq = points.length ? [points[points.length - 1], ...predicted] : predicted;
    s += `<polyline points="${seq.map((p) => `${x(p.lonMin).toFixed(1)},${y(p.latMin).toFixed(1)}`).join(" ")}" fill="none" stroke="#111" stroke-width="2.5" stroke-dasharray="7 5"/>`;
    for (const p of predicted) s += `<circle cx="${x(p.lonMin)}" cy="${y(p.latMin)}" r="5" fill="#fff" stroke="#111" stroke-width="2"/>`;
  }
  points.forEach((p, i) => {
    s += `<circle cx="${x(p.lonMin)}" cy="${y(p.latMin)}" r="5" fill="#111" stroke="#fff" stroke-width="1.5"/>`;
    if (numbered) s += `<text x="${x(p.lonMin) + 8}" y="${y(p.latMin) - 7}" font-size="14" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">${i + 1}</text>`;
  });
  if (eye) {
    const ex = x(eye.lonMin), ey = y(eye.latMin);
    s += `<circle cx="${ex}" cy="${ey}" r="11" fill="#fff" fill-opacity=".85" stroke="#111" stroke-width="3"/><circle cx="${ex}" cy="${ey}" r="3.6" fill="#111"/>`;
    s += `<text x="${ex + 15}" y="${ey - 12}" font-size="14" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">Eye</text>`;
  }
  s += `</svg>`;
  return s;
}

const latStr = (t) => fmtDM(t, "lat");
const lonStr = (t) => fmtDM(t, "lon");

function namesBox(storm) {
  const rows = NAMES.map(
    (n) => `<tr class="${n.type === storm.type ? "hp-here" : ""}"><th>${cap(n.type)}</th><td>${n.where}</td></tr>`,
  ).join("");
  return `<div class="hp-names"><p><strong>One kind of storm, three names.</strong> A tropical cyclone with winds this strong is called by a different name in different oceans. They are the same storm. Your storm is in ${storm.label}, so it is a <strong>${storm.type}</strong>.</p><table>${rows}</table><p class="hp-small">In the Northern Hemisphere the winds spin counterclockwise around the eye. In the Southern Hemisphere they spin clockwise.</p></div>`;
}

function scaleTable() {
  const rows = SCALE.slice(0, 5).concat(SCALE.slice(5)).map((c) => {
    const range = c.hi === Infinity ? `${c.lo} or more` : c.lo === 0 ? `under ${c.hi + 1}` : `${c.lo} to ${c.hi}`;
    return `<tr><th>${c.name}</th><td>${range}</td></tr>`;
  });
  return `<table class="hp-scale"><caption>Saffir-Simpson scale, wind speed in km/h</caption>${rows.join("")}</table>`;
}

function dataTable(set, { category = true, blankCat = true } = {}) {
  const t = set.track;
  const head = `<tr><th>Row</th><th>Time</th><th>Latitude</th><th>Longitude</th><th>Wind speed</th><th>Pressure</th><th>Sea surface temperature</th>${category ? "<th>Category</th>" : ""}</tr>`;
  const body = t
    .map(
      (p, i) =>
        `<tr><td>${i + 1}</td><td>${p.time}</td><td>${latStr(p.latMin)}</td><td>${lonStr(p.lonMin)}</td><td>${p.wind} km/h</td><td>${p.pressure} mb</td><td>${p.sst.toFixed(1)} °C</td>${category ? `<td class="hp-cell">${blankCat ? "" : ""}</td>` : ""}</tr>`,
    )
    .join("");
  return `<table class="hp-data">${head}${body}</table>`;
}

function header(set, title) {
  const s = set.storm;
  return `<header class="hp-head"><h2>${cap(s.type)} ${s.name}</h2><p class="hp-sub">${title}. A made-up storm in ${s.label}. Nothing here is a real storm.</p></header>`;
}

function convertPart(rows, n0 = 1) {
  const items = rows
    .map((q, i) => {
      const num = n0 + i;
      if (q.dir === "toDecimal") {
        const p = parts(q.total, q.axis);
        const what = q.axis === "lat" ? "latitude" : "longitude";
        return `<li>${p.deg}°${String(p.min).padStart(2, "0")}′ ${p.hemi} (${what}) = ${blank("6em")} ° as a decimal</li>`;
      }
      const dec = toDecimal(q.total);
      const what = q.axis === "lat" ? "latitude" : "longitude";
      return `<li>${dec.toFixed(2)}° (${what}) = ${blank("3em")}°${blank("3em")}′ ${blank("2em")}</li>`;
    })
    .join("");
  return `<ol class="hp-q" start="${n0}">${items}</ol>`;
}

// ---- the sets ----
export function renderSet(set, questionsEl, keyEl, { land } = {}) {
  const s = set.storm;
  const mode = s.mode;
  const spin = spinWay(s.region);
  const sgnRule = "South and west are negative. North and east are positive.";
  let q = "";
  let k = "";
  const key = (html) => (k += html);
  const tool = (t) => t.map((p) => `${p.time},${fmtTool(p.latMin, "lat")},${fmtTool(p.lonMin, "lon")},${p.wind},${p.pressure},${p.sst.toFixed(1)}`).join("\n");
  const prec = s.prec === 10 ? "Every position is a whole 10 minutes." : "";

  if (mode === "eye") {
    q += header(set, "Read the eye");
    q += `<p class="hp-rule">Each map shows the eye of a ${s.type} (the circle with a dot). Write its <strong>latitude</strong> (up the side) and <strong>longitude</strong> (along the bottom) in degrees and minutes. The short marks are 10 minutes apart. Anything within 5′ counts as right. ${prec}</p>`;
    set.eyes.forEach((e, i) => {
      q += `<section class="hp-part hp-eyepart"><h3>Map ${i + 1}</h3>${mapSVG({ win: e.win, land, eye: e.eye })}<p class="hp-ans">Latitude ${blank("2.5em")}° ${blank("2.5em")}′ ${blank("2em")} &nbsp; Longitude ${blank("2.5em")}° ${blank("2.5em")}′ ${blank("2em")}</p></section>`;
    });
    key(`<ol>${set.eyes.map((e, i) => `<li>Map ${i + 1}: ${latStr(e.eye.latMin)}, ${lonStr(e.eye.lonMin)} (${fmtDec(e.eye.latMin)}, ${fmtDec(e.eye.lonMin)}). Anything within 5′ of both counts.</li>`).join("")}</ol>`);
    return fill(questionsEl, keyEl, q, k);
  }

  if (mode === "convert") {
    q += header(set, "Degrees, minutes and decimals");
    q += `<p class="hp-rule">A position can be written two ways: degrees and minutes (30°15′ N) or a decimal (30.25°). There are 60 minutes in a degree, so divide the minutes by 60. <strong>${sgnRule}</strong> ${prec}</p>`;
    q += `<div class="hp-worked"><strong>Worked example.</strong> 18°30′ N: 30 ÷ 60 = 0.5, so it is 18.5°. 153°15′ W: 15 ÷ 60 = 0.25, and west is negative, so it is -153.25°. Going back: 18.5° is 18° and 0.5 × 60 = 30′, so 18°30′ N.</div>`;
    q += `<section class="hp-part"><h3>Minutes to a decimal</h3><p class="hp-small">Use a minus sign for south and west.</p>${convertPart(set.convert.slice(0, 3), 1)}</section>`;
    q += `<section class="hp-part"><h3>A decimal back to degrees and minutes</h3><p class="hp-small">Write the letter, too: N or S, E or W.</p>${convertPart(set.convert.slice(3), 4)}</section>`;
    q += namesBox(s);
    set.convert.forEach((c, i) => {
      if (c.dir === "toDecimal") key(`<li>${fmtDM(c.total, c.axis)} = ${fmtDec(c.total)}° (within 0.001)</li>`);
      else key(`<li>${toDecimal(c.total).toFixed(2)}° = ${fmtDM(c.total, c.axis)}</li>`);
    });
    k = `<ol class="hp-keylist">${k}</ol>`;
    return fill(questionsEl, keyEl, q, k);
  }

  // The storm modes: full, plot, predict.
  const t = set.track;
  q += header(set, mode === "full" ? "A whole storm, step by step" : mode === "plot" ? "Plot the track" : "Categories and a prediction");
  if (mode === "full") {
    q += `<section class="hp-part hp-eye"><h3>1. Find the eye</h3><p class="hp-rule">Write the latitude and longitude of the eye (the circle with a dot) in degrees and minutes. The short marks are 10 minutes apart. Anything within 5′ counts. ${prec}</p>${mapSVG({ win: set.eyeWin, land, eye: set.eye })}<p class="hp-ans">Latitude ${blank("2.5em")}° ${blank("2.5em")}′ ${blank("2em")} &nbsp; Longitude ${blank("2.5em")}° ${blank("2.5em")}′ ${blank("2em")}</p></section>`;
  }
  q += `<section class="hp-part hp-datapart"><h3>${mode === "full" ? "2. The data sheet" : "The data sheet"}</h3><p class="hp-rule">${mode === "full" ? "Row 1 is the same place as the eye you just found. Did you match it? " : ""}A weather satellite sends a reading every two hours. Wind speed, pressure and sea surface temperature are for the eye.</p>${dataTable(set, { category: mode !== "plot" })}</section>`;
  if (mode === "full") {
    const rows = set.convertRows;
    q += `<section class="hp-part"><h3>3. Minutes to decimals</h3><p class="hp-rule">Mapping software often wants decimals. ${sgnRule} Convert these rows (use a minus sign for south and west).</p><table class="hp-conv"><tr><th>Row</th><th>Latitude as a decimal</th><th>Longitude as a decimal</th></tr>${rows.map((r) => `<tr><td>${r + 1}</td><td></td><td></td></tr>`).join("")}</table></section>`;
  }
  if (mode !== "plot") {
    q += `<section class="hp-part"><h3>${mode === "full" ? "4. Categories" : "1. Categories"}</h3><p class="hp-rule">Use the scale to fill in the Category column of the data sheet. Then answer:</p><div class="hp-two">${scaleTable()}<ol class="hp-q"><li>The strongest wind is in row ${blank("2em")}, a ${blank("8em")}.</li><li>Is the storm getting stronger or weaker at row 8? ${blank("7em")}</li></ol></div></section>`;
  }
  if (mode === "full") {
    q += `<section class="hp-part"><h3>5. Names</h3>${namesBox(s)}<ol class="hp-q"><li>In ${s.label}, this storm is called a ${blank("7em")}.</li><li>The winds spin ${blank("9em")} around the eye here.</li></ol></section>`;
  }
  if (mode === "full" || mode === "plot") {
    q += `<section class="hp-part hp-plotpart"><h3>${mode === "full" ? "6. Plot the track" : "1. Plot the track"}</h3><p class="hp-rule">Plot rows 1 to 8 with a dot and its row number, then connect them in order. Read each latitude and longitude against the grid and the 10 minute marks.</p>${mapSVG({ win: set.win, land, numbered: false })}<ol class="hp-q"><li>Which way does the storm head at first (rows 1 to 2)? ${blank("7em")} And at the end (rows 7 to 8)? ${blank("7em")}</li><li>From row 1 to row 8 the eye moved ${blank("3em")}′ ${blank("6em")} (north or south) and ${blank("3em")}′ ${blank("6em")} (east or west).</li></ol></section>`;
  }
  if (mode === "full" || mode === "predict") {
    q += `<section class="hp-part"><h3>${mode === "full" ? "7. Where next?" : "2. Where next?"}</h3><p class="hp-rule">A straight-line guess keeps going the way the last step went. Last step: row 8 minus row 7. Write that step, then add it again and again to make four more points.</p><p class="hp-ans">The last step was ${blank("3em")}′ ${blank("6em")} (north or south) and ${blank("3em")}′ ${blank("6em")} (east or west).</p><table class="hp-conv"><tr><th>Guess</th><th>Latitude</th><th>Longitude</th></tr>${[1, 2, 3, 4].map((n) => `<tr><td>${n}</td><td></td><td></td></tr>`).join("")}</table></section>`;
  }

  // ---- the key ----
  const dm = (p) => `${latStr(p.latMin)}, ${lonStr(p.lonMin)}`;
  if (mode === "full") {
    key(`<p><strong>1. The eye:</strong> ${dm(set.eye)} (${fmtDec(set.eye.latMin)}, ${fmtDec(set.eye.lonMin)}). Within 5′ of both counts. It is row 1 of the data sheet.</p>`);
    key(`<p><strong>3. Decimals:</strong></p><ul>${set.convertRows.map((r) => `<li>Row ${r + 1}: ${fmtDec(t[r].latMin)}, ${fmtDec(t[r].lonMin)}</li>`).join("")}</ul>`);
  }
  if (mode !== "plot") {
    const peak = Math.max(...t.map((p) => p.wind));
    const at = t.findIndex((p) => p.wind === peak);
    key(`<p><strong>Categories</strong> (rows 1 to 8): ${t.map((p) => (p.cat.length === 1 ? "Cat " + p.cat : p.cat)).join(", ")}. Strongest: row ${at + 1} (${peak} km/h, ${SCALE.find((c) => c.id === t[at].cat).name}). At row 8 the storm is getting ${t[7].wind < t[6].wind ? "weaker" : "stronger"} (${t[6].wind} to ${t[7].wind} km/h).</p>`);
  }
  if (mode === "full" || mode === "plot") {
    const mv = describeMove(set.move);
    key(`<p><strong>Plot:</strong> first heading ${set.firstWay}, last heading ${set.lastWay}. Rows 1 to 8 moved ${mv.ns} and ${mv.ew} (net).</p>`);
  }
  if (mode === "full" || mode === "predict") {
    const a = t[6], b = t[7];
    key(`<p><strong>Where next:</strong> last step ${Math.abs(b.latMin - a.latMin)}′ ${b.latMin - a.latMin >= 0 ? "north" : "south"} and ${Math.abs(b.lonMin - a.lonMin)}′ ${b.lonMin - a.lonMin >= 0 ? "east" : "west"}. Guesses: ${set.predicted.map((p, i) => `${i + 1}. ${dm(p)}`).join("; ")}.</p>`);
  }
  if (mode === "full") key(`<p><strong>Names:</strong> ${s.type}; ${spin}.</p>`);
  key(`<div class="hp-keymap">${mapSVG({ win: set.win, land, points: t, predicted: mode === "plot" ? [] : set.predicted })}</div>`);
  key(`<p class="hp-small">To see it on the Hurricane Map Tool, paste these rows into the data box:</p><pre class="hp-csv">${tool(t)}</pre>`);
  return fill(questionsEl, keyEl, q, k);
}

function fill(questionsEl, keyEl, q, k) {
  questionsEl.innerHTML = q;
  keyEl.innerHTML = k;
}
