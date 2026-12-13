// Hurricane path practice sets: the logic, with no DOM, so tools/check_hurricane_practice.mjs
// can prove every answer.
//
// All positions are whole arcminutes: latitude north is positive, longitude east is positive
// (so west and south are negative). 60 arcminutes = 1 degree. Nothing here is a real storm.

// Tropical cyclones are one kind of storm with three names, by where they form.
export const NAMES = [
  { type: "hurricane", where: "the Atlantic, the Gulf of Mexico, and the Pacific east of 180 degrees (Mexico, Hawaii)" },
  { type: "typhoon", where: "the Northwest Pacific (Philippines, Taiwan, China, Japan)" },
  { type: "cyclone", where: "the Indian Ocean, and the South Pacific near Australia and Fiji" },
];

// start: where storms in the practice sets begin (degrees). heading0: compass heading at the
// start (270 = due west). turn: +1 turns right (clockwise on the compass) as a northern storm
// curves toward the pole, -1 turns left, which is the southern way.
export const REGIONS = {
  hawaii: { label: "Hawaii and the Central Pacific", type: "hurricane", lat: [14, 21], lon: [-150, -138], heading0: [255, 280], turn: 1 },
  gulf: { label: "Gulf of Mexico and the Caribbean", type: "hurricane", lat: [14, 24], lon: [-92, -68], heading0: [275, 305], turn: 1 },
  epac: { label: "Pacific coast of Mexico", type: "hurricane", lat: [10, 17], lon: [-112, -98], heading0: [285, 315], turn: 1 },
  wpac: { label: "Philippines, Taiwan and Japan", type: "typhoon", lat: [10, 22], lon: [125, 150], heading0: [285, 315], turn: 1 },
  nio: { label: "Bay of Bengal and the Arabian Sea", type: "cyclone", lat: [9, 17], lon: [82, 92], heading0: [300, 335], turn: 1 },
  spac: { label: "Coral Sea, Fiji and northern Australia", type: "cyclone", lat: [-20, -12], lon: [152, 172], heading0: [235, 260], turn: -1 },
  sio: { label: "Madagascar and the Indian Ocean", type: "cyclone", lat: [-18, -10], lon: [55, 78], heading0: [235, 260], turn: -1 },
};
export const REGION_IDS = Object.keys(REGIONS);

// Saffir-Simpson categories by wind speed in km/h, the ranges the 2027 manual prints.
// (The manual's table has no row for exactly 252 or 61 and a half; practice sets never land there.)
export const SCALE = [
  { id: "5", name: "Category 5", lo: 252, hi: Infinity },
  { id: "4", name: "Category 4", lo: 209, hi: 251 },
  { id: "3", name: "Category 3", lo: 178, hi: 208 },
  { id: "2", name: "Category 2", lo: 154, hi: 177 },
  { id: "1", name: "Category 1", lo: 119, hi: 153 },
  { id: "TS", name: "Tropical storm", lo: 62, hi: 118 },
  { id: "TD", name: "Tropical depression", lo: 0, hi: 61 },
];
export function category(wind) {
  for (const c of SCALE) if (wind >= c.lo && wind <= c.hi) return c;
  return null;
}

// ---- coordinate helpers ----
export function parts(total, axis) {
  const hemi = axis === "lat" ? (total >= 0 ? "N" : "S") : total >= 0 ? "E" : "W";
  const a = Math.abs(total);
  return { deg: Math.floor(a / 60), min: a % 60, hemi };
}
export function fmtDM(total, axis, sep = "′") {
  const p = parts(total, axis);
  return `${p.deg}°${String(p.min).padStart(2, "0")}${sep} ${p.hemi}`;
}
// The "paste into the Hurricane Map Tool" form: ASCII apostrophe, like the manual's sample.
export function fmtTool(total, axis) {
  const p = parts(total, axis);
  return `${p.deg}° ${String(p.min).padStart(2, "0")}' ${p.hemi}`;
}
export const toDecimal = (total) => Math.round((total / 60) * 10000) / 10000;
export const fmtDec = (total) => toDecimal(total).toFixed(4);

export function timeLabel(hour24) {
  const h = ((hour24 % 24) + 24) % 24;
  const ampm = h < 12 ? "AM" : "PM";
  const h12 = h % 12 === 0 ? 12 : h % 12;
  return `${h12}:00 ${ampm}`;
}

// ---- one storm: 8 data points two hours apart, like the manual's sample sheet ----
export function makeTrack(rng, regionId, { precision = 1 } = {}) {
  const r = REGIONS[regionId];
  const snap = (m) => Math.round(m / precision) * precision;
  let latMin = rng.int(r.lat[0] * 60, r.lat[1] * 60);
  let lonMin = rng.int(r.lon[0] * 60, r.lon[1] * 60);
  let heading = rng.int(r.heading0[0], r.heading0[1]);
  const start = 2 * rng.int(0, 11);
  const peakAt = rng.int(2, 5);
  const base = rng.int(112, 135);
  const peak = rng.int(150, 235);
  const pts = [];
  for (let i = 0; i < 8; i++) {
    // Winds build to a peak, then ease off.
    const shape = i <= peakAt ? i / peakAt : 1 - ((i - peakAt) / (7 - peakAt || 1)) * 0.5;
    let wind = Math.round(base + (peak - base) * shape + rng.int(-4, 4));
    wind = Math.max(105, Math.min(245, wind));
    const pressure = Math.round(1013 - (wind - 45) * 0.37 + rng.int(-3, 3));
    const sst = Math.max(26, Math.min(31.5, Math.round((29.4 - 0.09 * (Math.abs(latMin / 60) - 20) + rng.int(-4, 4) / 10) * 10) / 10));
    pts.push({ time: timeLabel(start + 2 * i), latMin: snap(latMin), lonMin: snap(lonMin), wind, pressure, sst, cat: category(wind).id });
    // Move 16 to 44 arcminutes along the heading, then curve toward the pole.
    const d = rng.int(16, 44);
    const rad = (heading * Math.PI) / 180;
    const cosLat = Math.cos((latMin / 60) * (Math.PI / 180));
    latMin += Math.round(d * Math.cos(rad));
    lonMin += Math.round((d * Math.sin(rad)) / cosLat);
    heading += r.turn * rng.int(0, 11);
  }
  return pts;
}

// The straight-line guess: keep going by the last step. Returns n points after the last one.
export function predictNext(pts, n = 4) {
  const a = pts[pts.length - 2];
  const b = pts[pts.length - 1];
  const dLat = b.latMin - a.latMin;
  const dLon = b.lonMin - a.lonMin;
  const out = [];
  for (let k = 1; k <= n; k++) out.push({ latMin: b.latMin + k * dLat, lonMin: b.lonMin + k * dLon });
  return out;
}

// A square window of whole degrees (arcminutes, multiples of 60) that holds the points.
export function windowFor(points, minSpanDeg = 6, margin = 1) {
  const lats = points.map((p) => p.latMin / 60);
  const lons = points.map((p) => p.lonMin / 60);
  const lat0 = Math.floor(Math.min(...lats)) - margin;
  const lat1 = Math.ceil(Math.max(...lats)) + margin;
  const lon0 = Math.floor(Math.min(...lons)) - margin;
  const lon1 = Math.ceil(Math.max(...lons)) + margin;
  const span = Math.max(lat1 - lat0, lon1 - lon0, minSpanDeg);
  const cLat = (lat0 + lat1) / 2;
  const cLon = (lon0 + lon1) / 2;
  const la = Math.floor(cLat - span / 2);
  const lo = Math.floor(cLon - span / 2);
  return { lat0: la * 60, lat1: (la + span) * 60, lon0: lo * 60, lon1: (lo + span) * 60, span };
}

// A 6 by 6 degree window with the eye somewhere inside it, at least a degree from every edge.
export function eyeWindow(rng, eye) {
  const e = Math.floor(eye.latMin / 60);
  const f = Math.floor(eye.lonMin / 60);
  const la = e - rng.int(1, 4);
  const lo = f - rng.int(1, 4);
  return { lat0: la * 60, lat1: (la + 6) * 60, lon0: lo * 60, lon1: (lo + 6) * 60, span: 6 };
}

// ---- the questions ----
export function convertQuestions(rng, regionId) {
  const r = REGIONS[regionId];
  const sgnLat = r.lat[0] < 0 ? -1 : 1;
  const sgnLon = r.lon[0] < 0 ? -1 : 1;
  const mk = (kind) => {
    const axis = kind === "lat" ? "lat" : "lon";
    const sgn = axis === "lat" ? sgnLat : sgnLon;
    const lo = axis === "lat" ? r.lat : r.lon;
    const deg = rng.int(Math.min(...lo.map(Math.abs)), Math.max(...lo.map(Math.abs)));
    return { axis, sgn, deg };
  };
  const out = [];
  // Three from degrees and minutes to a decimal.
  for (let i = 0; i < 3; i++) {
    const q = mk(i % 2 === 0 ? "lat" : "lon");
    const min = rng.int(1, 59);
    out.push({ dir: "toDecimal", axis: q.axis, total: q.sgn * (q.deg * 60 + min) });
  }
  // Three from a decimal (a multiple of 0.05 degree, so it is a whole number of minutes) back.
  for (let i = 0; i < 3; i++) {
    const q = mk(i % 2 === 0 ? "lon" : "lat");
    const min = 3 * rng.int(1, 19);
    out.push({ dir: "toDM", axis: q.axis, total: q.sgn * (q.deg * 60 + min) });
  }
  return out;
}

export function spinWay(regionId) {
  return REGIONS[regionId].lat[0] < 0 ? "clockwise" : "counterclockwise";
}

// The way a step points, as one of 8 compass words. Longitude minutes shrink by cos(latitude).
// A step that points within 4 degrees of the line between two words gets both ("south or southwest").
const WORDS8 = ["north", "northeast", "east", "southeast", "south", "southwest", "west", "northwest"];
export function compass8(dLatMin, dLonMin, latMin) {
  const east = dLonMin * Math.cos((latMin / 60) * (Math.PI / 180));
  const deg = ((Math.atan2(east, dLatMin) * 180) / Math.PI + 360) % 360;
  const low = Math.floor(deg / 45) % 8;
  const within = deg - Math.floor(deg / 45) * 45;
  if (Math.abs(within - 22.5) < 4) return `${WORDS8[low]} or ${WORDS8[(low + 1) % 8]}`;
  return WORDS8[within < 22.5 ? low : (low + 1) % 8];
}

// Net movement over the whole track, in arcminutes.
export function netMove(pts) {
  const a = pts[0];
  const b = pts[pts.length - 1];
  return { dLat: b.latMin - a.latMin, dLon: b.lonMin - a.lonMin };
}
export function describeMove(m) {
  const ns = m.dLat === 0 ? "no change in latitude" : `${Math.abs(m.dLat)}′ ${m.dLat > 0 ? "north" : "south"}`;
  const ew = m.dLon === 0 ? "no change in longitude" : `${Math.abs(m.dLon)}′ ${m.dLon > 0 ? "east" : "west"}`;
  return { ns, ew };
}

// Everything one practice set needs. mode: full | eye | plot | predict | convert
export function generateSet(rng, { region = "any", mode = "full", precision = "1" } = {}) {
  const pick = region === "any" ? rng.pick(REGION_IDS) : region;
  const prec = precision === "10" ? 10 : 1;
  const storm = { region: pick, ...REGIONS[pick] };
  const names = ["Alma", "Bruno", "Cleo", "Dario", "Elin", "Fabio", "Gita", "Hana", "Ivo", "Jada", "Kira", "Lars", "Mina", "Nico", "Opal", "Pablo", "Rina", "Sami", "Tessa", "Uma"];
  storm.name = rng.pick(names);
  storm.mode = mode;
  storm.prec = prec;
  const set = { storm };
  if (mode === "convert") {
    set.convert = convertQuestions(rng.fork(2), pick);
    return set;
  }
  if (mode === "eye") {
    // Three different eyes on three different maps (the region is the same for all of them).
    set.eyes = [];
    for (let i = 0; i < 3; i++) {
      const t = makeTrack(rng.fork(10 + i), pick, { precision: prec });
      const eye = { latMin: t[0].latMin, lonMin: t[0].lonMin };
      set.eyes.push({ eye, win: eyeWindow(rng.fork(20 + i), eye) });
    }
    return set;
  }
  set.track = makeTrack(rng.fork(1), pick, { precision: prec });
  set.win = windowFor(set.track);
  set.eye = { latMin: set.track[0].latMin, lonMin: set.track[0].lonMin };
  set.eyeWin = eyeWindow(rng.fork(3), set.eye);
  set.predicted = predictNext(set.track, 4);
  set.move = netMove(set.track);
  set.firstWay = compass8(set.track[1].latMin - set.track[0].latMin, set.track[1].lonMin - set.track[0].lonMin, set.track[0].latMin);
  set.lastWay = compass8(set.track[7].latMin - set.track[6].latMin, set.track[7].lonMin - set.track[6].lonMin, set.track[6].latMin);
  set.convert = convertQuestions(rng.fork(2), pick);
  // Which three data points to convert in "full": rows 1, a middle one, and the last.
  set.convertRows = [0, rng.int(2, 5), 7];
  return set;
}
