// Verifies the Hurricane Path Practice generator (rov2027/hurricane-practice.html):
// every generated set in every region and mode, with the answers checked a second,
// independent way.
//
//   node tools/check_hurricane_practice.mjs            300 sets per region and mode
//   node tools/check_hurricane_practice.mjs --gen 60   fewer
import { makeRng } from "../assets/js/unplugged/rng.js";
import {
  REGIONS, REGION_IDS, SCALE, category, parts, fmtDM, fmtTool, fmtDec, toDecimal, timeLabel,
  makeTrack, predictNext, windowFor, eyeWindow, convertQuestions, spinWay, netMove, generateSet, compass8,
} from "../assets/js/rov2027/hurricane-gen.js";

let n = 300;
const gi = process.argv.indexOf("--gen");
if (gi > 0) n = Number(process.argv[gi + 1]) || n;
let bad = 0;
const fail = (msg) => { bad++; if (bad < 25) console.log("FAIL:", msg); };
const eq = (a, b, msg) => { if (a !== b) fail(`${msg}: ${a} vs ${b}`); };

// 1. The wind scale covers every whole km/h with exactly one category, and matches the manual's rows.
const rows = [[252, "5"], [209, "4"], [178, "3"], [154, "2"], [119, "1"], [62, "TS"], [0, "TD"]];
for (let w = 0; w <= 400; w++) {
  const want = rows.find(([lo]) => w >= lo)[1];
  eq(category(w)?.id, want, `category(${w})`);
}
eq(SCALE.length, 7, "scale rows");

// 2. Degrees and minutes round-trip, with the right hemisphere letters.
for (let t = -179 * 60 - 59; t <= 179 * 60 + 59; t += 7) {
  for (const axis of ["lat", "lon"]) {
    const p = parts(t, axis);
    const back = Math.sign(t || 1) * (p.deg * 60 + p.min);
    eq(back, t === 0 ? 0 : t, `roundtrip ${axis} ${t}`);
    const want = axis === "lat" ? (t >= 0 ? "N" : "S") : t >= 0 ? "E" : "W";
    eq(p.hemi, want, `hemisphere ${axis} ${t}`);
    // And parse the printed text again, a second way.
    const m = fmtDM(t, axis).match(/^(\d+)°(\d\d)′ ([NSEW])$/);
    if (!m) { fail(`format ${t}`); continue; }
    const sign = m[3] === "S" || m[3] === "W" ? -1 : 1;
    eq(sign * (Number(m[1]) * 60 + Number(m[2])), t === 0 ? 0 : t, `parse ${axis} ${t}`);
    const tool = fmtTool(t, axis);
    if (!/^\d+° \d\d' [NSEW]$/.test(tool)) fail(`tool format ${tool}`);
  }
}
eq(timeLabel(0), "12:00 AM", "time 0");
eq(timeLabel(12), "12:00 PM", "time 12");
eq(timeLabel(14), "2:00 PM", "time 14");
eq(timeLabel(22), "10:00 PM", "time 22");

// 3. Generated sets.
const modes = ["full", "eye", "plot", "predict", "convert"];
const fresh = (s) => makeRng(s);
for (const region of REGION_IDS) {
  const R = REGIONS[region];
  for (const precision of ["1", "10"]) {
    for (const mode of modes) {
      for (let s = 1; s <= n; s++) {
        const rng = fresh(s * 7919 + region.length);
        const set = generateSet(rng, { region, mode, precision });
        const tag = `${region} ${mode} p${precision} #${s}`;
        // Determinism: the same seed gives the same set.
        const again = generateSet(fresh(s * 7919 + region.length), { region, mode, precision });
        if (JSON.stringify(set) !== JSON.stringify(again)) fail(`not deterministic ${tag}`);
        eq(set.storm.type, R.type, `type ${tag}`);
        const south = R.lat[0] < 0;
        const checkPoint = (p, what) => {
          if (!Number.isInteger(p.latMin) || !Number.isInteger(p.lonMin)) fail(`non-integer ${what} ${tag}`);
          if (precision === "10" && (p.latMin % 10 !== 0 || p.lonMin % 10 !== 0)) fail(`not on 10 ${what} ${tag}`);
          if (south ? p.latMin >= 0 : p.latMin <= 0) fail(`wrong hemisphere ${what} ${tag}`);
          if (Math.abs(p.latMin) > 60 * 40) fail(`latitude out of range ${what} ${tag}`);
          if (Math.abs(p.lonMin) > 60 * 180) fail(`longitude out of range ${what} ${tag}`);
        };
        if (mode === "convert" || mode === "full") {
          eq(set.convert.length, 6, `convert count ${tag}`);
          set.convert.forEach((q, i) => {
            const dec = q.total / 60;
            if (q.dir === "toDecimal") {
              if (Math.abs(Number(fmtDec(q.total)) - dec) > 0.00006) fail(`decimal ${tag} ${i}`);
              if (Math.sign(Number(fmtDec(q.total))) !== Math.sign(q.total)) fail(`decimal sign ${tag} ${i}`);
              if (Math.abs(toDecimal(q.total) - dec) > 0.00006) fail(`toDecimal ${tag}`);
            } else {
              // The decimal shown on the sheet is a multiple of 0.05, a whole number of minutes.
              const shown = Math.round(Math.abs(dec) * 100) / 100;
              if (Math.abs(shown * 100 % 5) > 1e-6 && Math.abs((shown * 100 % 5) - 5) > 1e-6) fail(`decimal not a multiple of 0.05 ${tag} ${i}: ${shown}`);
              if (Math.abs(q.total) % 3 !== 0) fail(`minutes not a multiple of 3 ${tag} ${i}`);
              const p = parts(q.total, q.axis);
              if (q.axis === "lat") { if (p.hemi !== (south ? "S" : "N")) fail(`lat letter ${tag}`); }
              else if (p.hemi !== (R.lon[0] < 0 ? "W" : "E")) fail(`lon letter ${tag}`);
            }
          });
        }
        if (mode === "eye") {
          eq(set.eyes.length, 3, `eyes ${tag}`);
          for (const { eye, win } of set.eyes) {
            checkPoint(eye, "eye");
            if (eye.latMin - win.lat0 < 60 || win.lat1 - eye.latMin < 60) fail(`eye near lat edge ${tag}`);
            if (eye.lonMin - win.lon0 < 60 || win.lon1 - eye.lonMin < 60) fail(`eye near lon edge ${tag}`);
            for (const v of [win.lat0, win.lat1, win.lon0, win.lon1]) if (v % 60 !== 0) fail(`window not whole degrees ${tag}`);
            eq(win.lat1 - win.lat0, 360, `window lat span ${tag}`);
            eq(win.lon1 - win.lon0, 360, `window lon span ${tag}`);
          }
        }
        if (mode !== "eye" && mode !== "convert") {
          const t = set.track;
          eq(t.length, 8, `track length ${tag}`);
          t.forEach((p, i) => {
            checkPoint(p, `point ${i}`);
            const w = p.wind;
            if (w < 105 || w > 245) fail(`wind range ${tag}: ${w}`);
            const wantCat = w >= 252 ? "5" : w >= 209 ? "4" : w >= 178 ? "3" : w >= 154 ? "2" : w >= 119 ? "1" : w >= 62 ? "TS" : "TD";
            eq(p.cat, wantCat, `category ${tag} ${w}`);
            if (p.pressure < 900 || p.pressure > 1013) fail(`pressure ${tag}: ${p.pressure}`);
            if (p.sst < 26 || p.sst > 31.5) fail(`sst ${tag}: ${p.sst}`);
            if (i > 0) {
              const dLat = p.latMin - t[i - 1].latMin;
              const dLon = (p.lonMin - t[i - 1].lonMin) * Math.cos((p.latMin / 60) * Math.PI / 180);
              const dist = Math.hypot(dLat, dLon);
              const slack = precision === "10" ? 14 : 3;
              if (dist < 16 - slack || dist > 44 + slack) fail(`step length ${tag} ${i}: ${dist.toFixed(1)}`);
            }
          });
          // Two-hour spacing, written as AM/PM times.
          const hourOf = (label) => { const m = label.match(/^(\d+):00 (AM|PM)$/); return (Number(m[1]) % 12) + (m[2] === "PM" ? 12 : 0); };
          for (let i = 1; i < 8; i++) eq((hourOf(t[i].time) - hourOf(t[i - 1].time) + 24) % 24, 2, `time step ${tag}`);
          // The window holds every point and the predicted ones.
          const w = set.win;
          for (const p of t) {
            if (p.latMin < w.lat0 || p.latMin > w.lat1 || p.lonMin < w.lon0 || p.lonMin > w.lon1) fail(`point outside window ${tag}`);
          }
          // The straight-line guess, brute force: add the last step again and again.
          const dLat = t[7].latMin - t[6].latMin;
          const dLon = t[7].lonMin - t[6].lonMin;
          let la = t[7].latMin, lo = t[7].lonMin;
          set.predicted.forEach((p, k) => {
            la += dLat; lo += dLon;
            if (p.latMin !== la || p.lonMin !== lo) fail(`prediction ${tag} ${k}`);
          });
          // Net movement.
          let sLat = 0, sLon = 0;
          for (let i = 1; i < 8; i++) { sLat += t[i].latMin - t[i - 1].latMin; sLon += t[i].lonMin - t[i - 1].lonMin; }
          eq(set.move.dLat, sLat, `net lat ${tag}`);
          eq(set.move.dLon, sLon, `net lon ${tag}`);
          // The compass words, by a second method: distance to each of the 8 directions.
          const bearing = (a, b) => {
            const north = b.latMin - a.latMin;
            const east = (b.lonMin - a.lonMin) * Math.cos((a.latMin / 60) * Math.PI / 180);
            let deg = Math.atan2(east, north) * 180 / Math.PI;
            if (deg < 0) deg += 360;
            const names = ["north", "northeast", "east", "southeast", "south", "southwest", "west", "northwest"];
            const dist = names.map((nm, k) => ({ nm, d: Math.min(Math.abs(deg - 45 * k), 360 - Math.abs(deg - 45 * k)) })).sort((x, y) => x.d - y.d);
            return { first: dist[0].nm, second: dist[1].nm, gap: dist[1].d - dist[0].d };
          };
          const wayOk = (text, a, b, what) => {
            const br = bearing(a, b);
            if (br.gap < 8) { if (!(text.includes(br.first) && text.includes(br.second) && text.includes(" or "))) fail(`${what} ${tag}: ${text} vs ${br.first}/${br.second}`); }
            else if (text !== br.first) fail(`${what} ${tag}: ${text} vs ${br.first}`);
          };
          wayOk(set.firstWay, t[0], t[1], "first way");
          wayOk(set.lastWay, t[6], t[7], "last way");
          // The eye is the first data row, and sits well inside its map.
          eq(set.eye.latMin, t[0].latMin, `eye lat ${tag}`);
          eq(set.eye.lonMin, t[0].lonMin, `eye lon ${tag}`);
          const e = set.eyeWin;
          if (set.eye.latMin - e.lat0 < 60 || e.lat1 - set.eye.latMin < 60 || set.eye.lonMin - e.lon0 < 60 || e.lon1 - set.eye.lonMin < 60) fail(`eye near an edge ${tag}`);
          // Winds do build and ease off: the peak is not the first or last row.
          const peak = Math.max(...t.map((p) => p.wind));
          const at = t.findIndex((p) => p.wind === peak);
          if (at === 0 || at === 7) fail(`peak at an end ${tag}`);
        }
      }
    }
  }
  // Which way the winds turn.
  eq(spinWay(region), R.lat[0] < 0 ? "clockwise" : "counterclockwise", `spin ${region}`);
}

// 4. "any" picks a real region.
for (let s = 1; s <= 50; s++) {
  const set = generateSet(makeRng(s), { region: "any", mode: "full" });
  if (!REGIONS[set.storm.region]) fail(`any picked ${set.storm.region}`);
}

eq(compass8(10, 0, 0), "north", "compass north"); eq(compass8(0, -10, 0), "west", "compass west"); eq(compass8(-10, 10, 0), "southeast", "compass se"); eq(compass8(-10, -4.14, 0), "south or southwest", "compass boundary");
console.log(bad === 0 ? `ok: ${REGION_IDS.length} regions x 2 precisions x ${modes.length} modes x ${n} sets` : `${bad} problems`);
process.exit(bad ? 1 : 0);
