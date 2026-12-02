// Turns an STL mesh into OpenSCAD code, and measures how close the result is to the original.
// Used by /stl/ (through stl-to-scad-worker.js). No DOM code, so node can test it.
//
// An STL is only triangles; the cylinders, planes and dimensions the designer used are gone. So this
// RECOVERS what it can:
//   phase 1  polyhedron()   lossless, always works (the safety net)
//   phase 2  2.5D layers    slices at every height where the mesh changes, merges identical neighbours,
//                           and writes linear_extrude layers; round holes become circle(). Exact for parts
//                           whose side walls are vertical (plates, brackets, mounts); stepped on slopes.
// Meshes are { points: [[x,y,z]...], faces: [[a,b,c]...] }, faces counter-clockwise from outside (STL order).

const WELD = 1e-4;

// ---- reading ----
export function parseStl(buf) {
  const u8 = buf instanceof Uint8Array ? buf : new Uint8Array(buf);
  const dv = new DataView(u8.buffer, u8.byteOffset, u8.byteLength);
  if (u8.byteLength >= 84) {
    const n = dv.getUint32(80, true);
    if (84 + 50 * n === u8.byteLength) {
      const t = new Float64Array(n * 9);
      for (let i = 0; i < n; i++) for (let k = 0; k < 9; k++) t[i * 9 + k] = dv.getFloat32(84 + 50 * i + 12 + 4 * k, true);
      return t;
    }
  }
  const text = new TextDecoder().decode(u8);
  const nums = [];
  for (const m of text.matchAll(/vertex\s+(\S+)\s+(\S+)\s+(\S+)/gi)) nums.push(+m[1], +m[2], +m[3]);
  if (!nums.length || nums.length % 9) throw new Error("This is not a readable STL file.");
  return Float64Array.from(nums);
}

// Weld vertices (rounded to WELD), drop degenerate triangles.
export function weld(tris, tol = WELD) {
  const map = new Map(), points = [], faces = [];
  const id = (x, y, z) => {
    const key = Math.round(x / tol) + "," + Math.round(y / tol) + "," + Math.round(z / tol);
    let i = map.get(key);
    if (i === undefined) { i = points.length; map.set(key, i); points.push([Math.round(x / tol) * tol, Math.round(y / tol) * tol, Math.round(z / tol) * tol]); }
    return i;
  };
  for (let t = 0; t < tris.length; t += 9) {
    const a = id(tris[t], tris[t + 1], tris[t + 2]), b = id(tris[t + 3], tris[t + 4], tris[t + 5]), c = id(tris[t + 6], tris[t + 7], tris[t + 8]);
    if (a === b || b === c || a === c) continue;
    faces.push([a, b, c]);
  }
  // Triangles with (nearly) no area also go.
  const keep = faces.filter(([a, b, c]) => {
    const p = points[a], q = points[b], r = points[c];
    const ux = q[0] - p[0], uy = q[1] - p[1], uz = q[2] - p[2], vx = r[0] - p[0], vy = r[1] - p[1], vz = r[2] - p[2];
    return Math.hypot(uy * vz - uz * vy, uz * vx - ux * vz, ux * vy - uy * vx) > 1e-9;
  });
  return { points, faces: keep };
}
export const meshFromBuffer = (buf) => weld(parseStl(buf));

// ---- measuring ----
export function stats(mesh) {
  const min = [Infinity, Infinity, Infinity], max = [-Infinity, -Infinity, -Infinity];
  for (const p of mesh.points) for (let k = 0; k < 3; k++) { if (p[k] < min[k]) min[k] = p[k]; if (p[k] > max[k]) max[k] = p[k]; }
  let vol = 0;
  const edges = new Map();
  for (const [a, b, c] of mesh.faces) {
    const p = mesh.points[a], q = mesh.points[b], r = mesh.points[c];
    vol += (p[0] * (q[1] * r[2] - q[2] * r[1]) - p[1] * (q[0] * r[2] - q[2] * r[0]) + p[2] * (q[0] * r[1] - q[1] * r[0])) / 6;
    for (const [u, v] of [[a, b], [b, c], [c, a]]) {
      const k = u + "," + v; edges.set(k, (edges.get(k) || 0) + 1);
    }
  }
  // Closed: every edge is matched by its reverse the same number of times (an edge two parts share may be used twice).
  // A few unmatched edges (under 1%) are what OpenSCAD itself leaves where stacked layers touch; slicing and the score still work.
  let unmatched = 0;
  for (const [k, n] of edges) { const [u, v] = k.split(","); if (edges.get(v + "," + u) !== n) unmatched++; }
  const watertight = mesh.faces.length > 0 && unmatched === 0, closedEnough = mesh.faces.length > 0 && unmatched <= 0.01 * edges.size;
  return { min, max, size: max.map((m, k) => m - min[k]), volume: vol, watertight, closedEnough, triangles: mesh.faces.length };
}

let SNAP = 0;   // when set, a number within SNAP of a whole or half number is printed as that number (0.993 -> 1, 74.998 -> 75)
const snapv = (v) => { if (!SNAP) return v; const r = Math.round(v * 2) / 2; return Math.abs(v - r) < SNAP ? r : v; };
const num = (v) => { v = snapv(v); const s = (Math.round(v * 1000) / 1000).toString(); return s === "-0" ? "0" : s; };

// ---- phase 1: polyhedron ----
export function toPolyhedron(mesh, name = "part") {
  const s = stats(mesh);
  const pts = mesh.points.map((p) => `[${num(p[0])},${num(p[1])},${num(p[2])}]`).join(",\n  ");
  // OpenSCAD wants faces clockwise seen from outside; STL is counter-clockwise, so each face is reversed.
  const fcs = mesh.faces.map(([a, b, c]) => `[${c},${b},${a}]`).join(",\n  ");
  return `// ${name}: every triangle of the STL, as a polyhedron. Lossless, but it is only a mesh.\n` +
    `// bounding box ${s.size.map((v) => num(v)).join(" x ")} mm, volume ${num(s.volume)} mm^3, ${s.triangles} triangles\n` +
    `polyhedron(points = [\n  ${pts}\n], faces = [\n  ${fcs}\n]);\n`;
}

// ---- phase 2: layers ----
// The segments where the plane z cuts the mesh, chained into closed loops of [x,y].
// Returns null if the loops do not close (the mesh has holes in it).
function sliceLoops(mesh, z) {
  const { points, faces } = mesh;
  const edgePoint = new Map();
  const cut = (i, j) => {
    const a = Math.min(i, j), b = Math.max(i, j), key = a + "_" + b;
    if (!edgePoint.has(key)) {
      const p = points[a], q = points[b], t = (z - p[2]) / (q[2] - p[2]);
      edgePoint.set(key, [p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t]);
    }
    return key;
  };
  const segs = [], out = new Map();
  for (const [a, b, c] of faces) {
    const above = [points[a][2] > z, points[b][2] > z, points[c][2] > z];
    const n = above.filter(Boolean).length;
    if (n === 0 || n === 3) continue;
    // The tip is the lone vertex on its side; walking the triangle counter-clockwise keeps material on the left.
    const v = [a, b, c], lone = n === 1 ? above.indexOf(true) : above.indexOf(false);
    const p0 = v[lone], p1 = v[(lone + 1) % 3], p2 = v[(lone + 2) % 3];
    const e1 = cut(p0, p1), e2 = cut(p0, p2);
    const sg = { from: n === 1 ? e2 : e1, to: n === 1 ? e1 : e2, used: false };
    segs.push(sg); (out.get(sg.from) || out.set(sg.from, []).get(sg.from)).push(sg);
  }
  const loops = [];
  for (const s0 of segs) {
    if (s0.used) continue;
    const loop = []; let sg = s0, end = null;
    while (sg) { sg.used = true; loop.push(edgePoint.get(sg.from)); end = sg.to; sg = (out.get(end) || []).find((x) => !x.used); }
    if (end !== s0.from) return null;   // the chain did not close: the mesh has a gap
    loops.push(loop);
  }
  return loops;
}

const area = (l) => { let s = 0; for (let i = 0; i < l.length; i++) { const p = l[i], q = l[(i + 1) % l.length]; s += p[0] * q[1] - q[0] * p[1]; } return s / 2; };
function inside(pt, l) {
  let c = false;
  for (let i = 0, j = l.length - 1; i < l.length; j = i++) {
    if ((l[i][1] > pt[1]) !== (l[j][1] > pt[1]) && pt[0] < ((l[j][0] - l[i][0]) * (pt[1] - l[i][1])) / (l[j][1] - l[i][1]) + l[i][0]) c = !c;
  }
  return c;
}

// Drops points that sit on a straight line (a triangulated flat face leaves many).
function simplifyLoop(l, eps = 1e-4) {
  let out = l.slice(), changed = true;
  while (changed && out.length > 3) {
    changed = false;
    for (let i = 0; i < out.length && out.length > 3; i++) {
      const p = out[(i + out.length - 1) % out.length], q = out[i], r = out[(i + 1) % out.length];
      const cr = (q[0] - p[0]) * (r[1] - q[1]) - (q[1] - p[1]) * (r[0] - q[0]);
      if (Math.abs(cr) < eps * (Math.hypot(r[0] - p[0], r[1] - p[1]) + 1e-9)) { out.splice(i, 1); i--; changed = true; }
    }
  }
  return out;
}

// A cross-section: loops with how deeply each is nested (even = material outline, odd = hole).
function section(loops) {
  const ls = loops.map((l) => simplifyLoop(l)).filter((l) => l.length >= 3 && Math.abs(area(l)) > 1e-6);
  return ls.map((l, i) => {
    let depth = 0, parent = -1, pa = Infinity;
    ls.forEach((o, j) => { if (j !== i && inside(l[0], o) && Math.abs(area(o)) < pa) { pa = Math.abs(area(o)); parent = j; } if (j !== i && inside(l[0], o)) depth++; });
    return { pts: l, depth, parent, area: Math.abs(area(l)) };
  });
}

// Same loops (to tol mm) in any order, starting point or direction.
function canon(sec) {
  return sec.map((s) => {
    let l = s.pts.slice(); if (area(l) < 0) l.reverse();
    let m = 0; for (let i = 1; i < l.length; i++) if (l[i][0] < l[m][0] - 1e-9 || (Math.abs(l[i][0] - l[m][0]) < 1e-9 && l[i][1] < l[m][1])) m = i;
    return { l: l.slice(m).concat(l.slice(0, m)), depth: s.depth };
  }).sort((a, b) => a.l[0][0] - b.l[0][0] || a.l[0][1] - b.l[0][1] || a.depth - b.depth);
}
function sameSection(a, b, tol = 0.01) {
  if (a.length !== b.length) return false;
  const ca = canon(a), cb = canon(b);
  for (let i = 0; i < ca.length; i++) {
    if (ca[i].depth !== cb[i].depth || ca[i].l.length !== cb[i].l.length) return false;
    for (let k = 0; k < ca[i].l.length; k++) if (Math.abs(ca[i].l[k][0] - cb[i].l[k][0]) > tol || Math.abs(ca[i].l[k][1] - cb[i].l[k][1]) > tol) return false;
  }
  return true;
}

// A loop of 16 or more points whose distance from its center stays within 1% of the average is a circle.
function circleOf(l) {
  if (l.length < 16) return null;
  const cx = l.reduce((s, p) => s + p[0], 0) / l.length, cy = l.reduce((s, p) => s + p[1], 0) / l.length;
  const rs = l.map((p) => Math.hypot(p[0] - cx, p[1] - cy)), r = rs.reduce((s, v) => s + v, 0) / rs.length;
  if (!(r > 0) || Math.max(...rs.map((v) => Math.abs(v - r))) / r > 0.01) return null;
  // An evenly spaced ring: no long stretch of the loop without a point (a rounded rectangle has points only at its corners).
  const ang = l.map((p) => Math.atan2(p[1] - cy, p[0] - cx)).sort((a, b) => a - b);
  let gap = ang[0] + 2 * Math.PI - ang[ang.length - 1];
  for (let i = 1; i < ang.length; i++) gap = Math.max(gap, ang[i] - ang[i - 1]);
  if (gap > (2.5 * 2 * Math.PI) / l.length) return null;
  const cxm = (Math.max(...l.map((p) => p[0])) + Math.min(...l.map((p) => p[0]))) / 2;
  if (Math.abs(cxm - cx) / r > 0.05) return null;
  return { cx, cy, r, n: l.length };
}

// Returns { layers: [{ z0, z1, sec }] } or { error }.
export function slices(mesh, { maxLayers = 200, tol = 0.01, thin = 0, bores = [] } = {}) {
  const zs = [...new Set(mesh.points.map((p) => Math.round(p[2] / 1e-3)))].sort((a, b) => a - b).map((v) => v * 1e-3);
  if (zs.length < 2) return { error: "The mesh is flat." };
  if (zs.length > 4000) return { error: "too many heights" };
  const raw = [];
  for (let i = 0; i + 1 < zs.length; i++) {
    const zm = (zs[i] + zs[i + 1]) / 2, loops0 = sliceLoops(mesh, zm);
    if (loops0 === null) return { error: "The mesh has holes in it (it is not watertight), so it cannot be cut into layers." };
    const on = bores.length ? onBores(bores, zm) : null, loops = on ? loops0.map((l) => stripLoop(l, on)) : loops0;
    raw.push({ z0: zs[i], z1: zs[i + 1], sec: section(loops) });
  }
  const layers = [];
  for (const L of raw) {
    const last = layers[layers.length - 1];
    // Compared with the first section of the run, so slow drift (a rounded edge) cannot creep past the tolerance.
    if (last && Math.abs(last.z1 - L.z0) < 1e-9 && sameSection(last.ref, L.sec, tol)) last.z1 = L.z1;
    else layers.push({ ...L, ref: L.sec });
  }
  // Slivers (the steps of a rounded edge) are absorbed by the thicker neighbour, which keeps the model readable.
  const same = (a, b) => Math.abs(a.z1 - b.z0) < 1e-9 && sameSection(a.ref, b.sec, tol);
  for (let guard = 0; guard < 10000; guard++) {
    let k = -1, t = thin;
    layers.forEach((l, i) => { if (l.z1 - l.z0 < t && layers.length > 1) { t = l.z1 - l.z0; k = i; } });
    if (k < 0) break;
    const L = layers[k], prev = layers[k - 1], next = layers[k + 1];
    const touchPrev = prev && Math.abs(prev.z1 - L.z0) < 1e-9, touchNext = next && Math.abs(L.z1 - next.z0) < 1e-9;
    if (touchPrev && (!touchNext || prev.z1 - prev.z0 >= next.z1 - next.z0)) { prev.z1 = L.z1; layers.splice(k, 1); }
    else if (touchNext) { next.z0 = L.z0; layers.splice(k, 1); }
    else if (!prev && !next) break;
    else { layers.splice(k, 1); }   // a thin layer standing alone: dropped
    for (let i = layers.length - 1; i > 0; i--) if (same(layers[i - 1], layers[i])) { layers[i - 1].z1 = layers[i].z1; layers.splice(i, 1); }
  }
  const real = layers.filter((l) => l.sec.length);
  if (real.length > maxLayers) return { error: `This part has ${real.length} layers: its sides are sloped or curved, so it is not a 2.5D part.` };
  return { layers: real, raw };
}

// Turn the mesh so axis (0 = X, 1 = Y, 2 = Z) points up; cyclic, so it stays a rotation and not a mirror image.
const PERM = { 0: { to: (p) => [p[1], p[2], p[0]], back: "[[0, 0, 1, 0], [1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1]]" }, 1: { to: (p) => [p[2], p[0], p[1]], back: "[[0, 1, 0, 0], [0, 0, 1, 0], [1, 0, 0, 0], [0, 0, 0, 1]]" } };

// A run of stacked sections whose corners move in a straight line as the height goes up is a slope (a chamfer, a
// wedge, a drafted wall), not a staircase: it becomes one piece, the hull of its first and last section.
const convexLoop = (l) => { let sgn = 0; for (let i = 0; i < l.length; i++) { const p = l[i], q = l[(i + 1) % l.length], r = l[(i + 2) % l.length], c = (q[0] - p[0]) * (r[1] - q[1]) - (q[1] - p[1]) * (r[0] - q[0]); if (Math.abs(c) < 1e-9) continue; if (!sgn) sgn = Math.sign(c); else if (Math.sign(c) !== sgn) return false; } return true; };
function findTapers(stacks, tol) {
  const cen = (l) => [l.reduce((q, p) => q + p[0], 0) / l.length, l.reduce((q, p) => q + p[1], 0) / l.length];
  const ccw = (l) => (area(l) < 0 ? l.slice().reverse() : l);
  const align = (ref, l) => { l = ccw(l); let k = 0, best = Infinity; l.forEach((p, i) => { const d = Math.hypot(p[0] - ref[0][0], p[1] - ref[0][1]); if (d < best) { best = d; k = i; } }); return l.slice(k).concat(l.slice(0, k)); };
  const used = new Set(), out = [];
  const sorted = stacks.slice().sort((a, b) => a.z0 - b.z0);
  for (const S of sorted) {
    if (used.has(S)) continue;
    if (S.depth % 2 || circleOf(S.pts) || !convexLoop(S.pts) || S.pts.length > 12) { continue; }
    let chain = [S], last = S;
    for (;;) {
      const T = sorted.find((x) => !used.has(x) && x !== S && !chain.includes(x) && x.depth === S.depth && Math.abs(x.z0 - last.z1) < 1e-9 && x.pts.length === S.pts.length && Math.hypot(...cen(x.pts).map((v, k) => v - cen(S.pts)[k])) < 0.5 * Math.max(10, Math.hypot(...[0, 1].map((k) => Math.max(...S.pts.map((p) => p[k])) - Math.min(...S.pts.map((p) => p[k]))))));
      if (!T) break;
      const trial = chain.concat(T), ref = ccw(S.pts), L = trial.map((x, i) => (i ? align(ref, x.pts) : ref)), zc = trial.map((x) => (x.z0 + x.z1) / 2);
      const n = trial.length - 1;
      let ok = zc[n] - zc[0] > 1e-6;
      for (let v = 0; ok && v < ref.length; v++) for (let k = 0; ok && k < 2; k++) for (let i = 1; i < n; i++) {
        const pred = L[0][v][k] + ((L[n][v][k] - L[0][v][k]) * (zc[i] - zc[0])) / (zc[n] - zc[0]);
        if (Math.abs(pred - L[i][v][k]) > 3 * tol) { ok = false; break; }
      }
      if (!ok) break;
      chain = trial; last = T;
    }
    if (chain.length < 3) continue;
    const ref = ccw(S.pts), L = chain.map((x, i) => (i ? align(ref, x.pts) : ref)), zc = chain.map((x) => (x.z0 + x.z1) / 2), n = chain.length - 1;
    const at = (z) => L[0].map((p, v) => [0, 1].map((k) => p[k] + ((L[n][v][k] - p[k]) * (z - zc[0])) / (zc[n] - zc[0])));
    const move = Math.max(...L[0].flatMap((p, v) => [0, 1].map((k) => Math.abs(L[n][v][k] - p[k]))));
    if (move < 3 * tol) continue;   // hardly moves: ordinary drift, left to the usual merging
    const z0 = chain[0].z0, z1 = chain[n].z1, bot = at(z0), top = at(z1);
    if (!convexLoop(bot) || !convexLoop(top)) continue;
    chain.forEach((x) => used.add(x));
    out.push({ z0, z1, pts: bot, top, depth: S.depth, area: (area(bot) + area(top)) / 2, taper: true });
  }
  return stacks.filter((x) => !used.has(x)).concat(out);
}

// Is this outline a plain primitive? A rectangle becomes a cube, a circle a cylinder, a rectangle with equal rounded corners a hull of four cylinders.
function primitiveOf(pts) {
  const xs = pts.map((p) => p[0]), ys = pts.map((p) => p[1]);
  const x0 = Math.min(...xs), x1 = Math.max(...xs), y0 = Math.min(...ys), y1 = Math.max(...ys), e = 2e-3;
  const on = (v, t) => Math.abs(v - t) < e;
  if (pts.length === 4 && pts.every((p, i) => { const q = pts[(i + 1) % 4]; return on(p[0], q[0]) || on(p[1], q[1]); }) && x1 - x0 > e && y1 - y0 > e) return { kind: "rect", x0, y0, x1, y1 };
  const c = circleOf(pts);
  if (c) return { kind: "circle", ...c };
  if (pts.length >= 8) {
    // r from where the bottom edge starts; every point must then lie on the box or on a corner circle of that radius.
    const bottom = pts.filter((p) => on(p[1], y0)).map((p) => p[0]);
    if (bottom.length >= 2) {
      const r = Math.min(...bottom) - x0;
      if (r > 0.02 && r * 2 < Math.min(x1 - x0, y1 - y0) - e) {
        const cs = [[x0 + r, y0 + r], [x1 - r, y0 + r], [x1 - r, y1 - r], [x0 + r, y1 - r]], tol = 0.03 * r + 0.005;
        let arc = 0;
        const fits = pts.every((p) => {
          if (on(p[0], x0) || on(p[0], x1) || on(p[1], y0) || on(p[1], y1)) {
            // a point on the box must sit on a straight stretch, not inside a corner square
            const inCorner = cs.some((q) => Math.abs(p[0] - q[0]) < r - e && Math.abs(p[1] - q[1]) < r - e && (p[0] - q[0]) * (q[0] < (x0 + x1) / 2 ? -1 : 1) > 0 && (p[1] - q[1]) * (q[1] < (y0 + y1) / 2 ? -1 : 1) > 0);
            return !inCorner || cs.some((q) => Math.abs(Math.hypot(p[0] - q[0], p[1] - q[1]) - r) < tol);
          }
          arc++;
          return cs.some((q) => Math.abs(Math.hypot(p[0] - q[0], p[1] - q[1]) - r) < tol);
        });
        if (fits && arc >= 4) return { kind: "round", x0, y0, x1, y1, r, fn: Math.max(8, 4 * (Math.round(arc / 4) + 1)) };
      }
    }
  }
  return null;
}

// Follows each loop upward from layer to layer: a loop that keeps its shape (within tol) is one piece standing over
// a range of heights. The outline of a box and the outline of its cavity are separate pieces, so each is written once.
function stackLoops(raw, tol, thin) {
  let open = [], done = [];
  for (const L of raw) {
    const next = [];
    for (const lp of L.sec) {
      const hit = open.find((st) => !st.taken && st.depth === lp.depth && Math.abs(st.z1 - L.z0) < 1e-9 && sameSection([st.ref], [lp], tol));
      // The piece keeps the outline of its thickest layer (the first layers of a rounded edge are the smallest).
      if (hit) { hit.taken = true; hit.z1 = L.z1; if (L.z1 - L.z0 > hit.repH) { hit.pts = lp.pts; hit.area = lp.area; hit.repH = L.z1 - L.z0; } next.push(hit); }
      else next.push({ z0: L.z0, z1: L.z1, pts: lp.pts, ref: lp, depth: lp.depth, area: lp.area, repH: L.z1 - L.z0, taken: true });
    }
    for (const st of open) if (!st.taken) done.push(st);
    open = next; for (const st of open) st.taken = false;
  }
  let stacks = done.concat(open);
  stacks = findTapers(stacks, tol);
  // Slivers (the steps of a rounded edge or a rounded floor) are absorbed by the thicker piece they sit against.
  const centre = (l) => [l.reduce((q, p) => q + p[0], 0) / l.length, l.reduce((q, p) => q + p[1], 0) / l.length];
  for (let guard = 0; guard < 20000; guard++) {
    let k = -1, t = thin;
    stacks.forEach((st, i) => { if (!st.fixed && !st.taper && st.z1 - st.z0 < t) { t = st.z1 - st.z0; k = i; } });
    if (k < 0) break;
    const S = stacks[k], c = centre(S.pts);
    const near = stacks.filter((T) => T !== S && T.depth === S.depth && !T.taper && Math.abs(S.area - T.area) <= 0.25 * Math.max(S.area, T.area) && (Math.abs(T.z1 - S.z0) < 1e-9 || Math.abs(S.z1 - T.z0) < 1e-9) && (inside(c, T.pts) || inside(centre(T.pts), S.pts)));
    if (!near.length) { S.fixed = true; continue; }
    const T = near.sort((a, b) => b.z1 - b.z0 - (a.z1 - a.z0))[0];
    T.z0 = Math.min(T.z0, S.z0); T.z1 = Math.max(T.z1, S.z1);
    stacks.splice(k, 1);
  }
  return stacks.sort((a, b) => a.depth - b.depth || a.z0 - b.z0 || a.z1 - b.z1);
}


// at: the text for where it goes ("x, y"); a repeated shape passes "p[0], p[1]" and is written once in a loop.
// k: named constants of the box ({ len, w, h, th, r }): a number equal to one of them, or to len - 2 * th and so on, prints as that.
function primCode(q, z0, h, names, at, k) {
  const nm = (d) => names.get(Math.round(d * 100) / 100) || num(d);
  const same = (a, b) => Math.abs(a - b) < 5e-4;
  const along = (v, full, name) => (!k ? num(v) : same(v, full) ? name : same(v, full - k.th) ? `${name} - th` : same(v, full - 2 * k.th) ? `${name} - 2 * th` : num(v));
  const off = (v) => (k && k.th && same(snapv(v), k.th) ? "th" : num(v));
  const where = (x, y) => (at ? `[${at}, ${num(z0)}]` : Math.abs(z0) < 1e-9 ? `[${off(x)}, ${off(y)}]` : `[${off(x)}, ${off(y)}, ${off(z0)}]`);
  const put = (x, y) => (!at && num(x) === "0" && num(y) === "0" && num(z0) === "0" ? "" : `translate(${where(x, y)}) `);   // nothing to move: no translate
  const size = (q2) => `${along(snapv(q2.x1) - snapv(q2.x0), k && k.len, "len")}, ${along(snapv(q2.y1) - snapv(q2.y0), k && k.w, "w")}, ${along(h, k && k.h, "h")}`;
  if (q.kind === "rect") return `${put(q.x0, q.y0)}cube([${size(q)}]);`;
  if (q.kind === "circle") return `${put(q.cx, q.cy)}cylinder(d = ${nm(q.r * 2)}, h = ${num(h)}, $fn = ${Math.max(16, q.n)});`;
  return `${put(q.x0, q.y0)}rbox([${size(q)}], ${k && k.r && same(q.r, k.r) ? "r" : num(q.r)}, ${q.fn});`;
}
const primKey = (q, h) => [q.kind, ...(q.kind === "circle" ? [q.r * 2, q.n] : [snapv(q.x1) - snapv(q.x0), snapv(q.y1) - snapv(q.y0), q.r || 0]), h].map((v) => (typeof v === "number" ? num(v) : v)).join("|");
const primAt = (q) => (q.kind === "circle" ? [q.cx, q.cy] : [q.x0, q.y0]);

export function toLayers(mesh0, name = "part", axis = 2) {
  const mesh = axis === 2 ? mesh0 : { points: mesh0.points.map(PERM[axis].to), faces: mesh0.faces };
  // From the tidiest model to the most exact: take the first whose volume is within 1.5% of the mesh's own.
  const size = stats(mesh).size, vol = Math.abs(stats(mesh).volume);
  // Round holes that run straight through are found first and cut out as cylinders, so they do not nick the outlines.
  const zb = findBores(mesh, faceInfo(mesh), { n: [0, 0, 1], u: [1, 0, 0], v: [0, 1, 0] }, true).filter((b) => b.s1 - b.s0 > 0.05);
  const holesZ = zb.filter((b) => b.cover >= 200);   // a short arc is a rounded corner: its points are straightened, but it is not a hole
  const boreVol = holesZ.reduce((q, b) => q + Math.PI * b.r * b.r * (b.s1 - b.s0), 0);
  let stacks = null;
  for (const [tf, th, ok] of [[0.0005, 0.005, 0.035], [0.0002, 0.002, 0.02], [0, 0, 0.015]]) {
    const tol = Math.max(0.01, tf * Math.max(...size)), r = slices(mesh, { tol, thin: 0, maxLayers: 1e9, bores: holesZ });
    if (r.error) return { error: r.error };
    stacks = stackLoops(r.raw, tol, th * size[2]);
    const v = stacks.reduce((a, st) => a + (st.z1 - st.z0) * (st.depth % 2 ? -st.area : st.area), 0) - boreVol;
    if (Math.abs(v - vol) <= ok * vol) break;
    if (th === 0) return { error: "The sides are sloped or curved, so stacked layers do not match this part." };
  }
  if (stacks.length > 200) return { error: `This part needs ${stacks.length} pieces: its sides are sloped or curved, so it is not a 2.5D part.` };
  SNAP = Math.min(0.015, 0.0002 * Math.max(...size));   // print 0.993 as 1 and 74.998 as 75 (reset before returning)
  // Diameters used more than once get a name at the top.
  const cnt = new Map();
  const dOf = (c) => Math.round(c.r * 2 * 100) / 100;
  for (const st of stacks) { const c = circleOf(st.pts); if (c) cnt.set(dOf(c), (cnt.get(dOf(c)) || 0) + 1); }
  for (const b of holesZ) cnt.set(Math.round(b.r * 200) / 100, (cnt.get(Math.round(b.r * 200) / 100) || 0) + 1);
  const names = new Map();
  [...cnt].filter(([, n]) => n >= 2).sort((a, b) => a[0] - b[0]).forEach(([d]) => names.set(d, "d_" + String(d).replace(".", "_")));
  // A box with a wall: the biggest outline at level 0 and a cavity at level 1 that sits the same distance inside it on every side.
  let consts = null;
  {
    const prim = (st) => { const q = st.taper ? null : primitiveOf(st.pts); return q && q.kind !== "circle" ? q : null; };
    const big = stacks.filter((st) => st.depth === 0 && prim(st)).sort((a, b) => b.area - a.area)[0];
    if (big) {
      const o = prim(big), sx = (q, e) => snapv(q[e]);
      for (const cv of stacks.filter((st) => st.depth === 1 && prim(st)).sort((a, b) => b.area * (b.z1 - b.z0) - a.area * (a.z1 - a.z0))) {   // the biggest cavity by volume, not a thin groove
        const q = prim(cv), t = [sx(q, "x0") - sx(o, "x0"), sx(q, "y0") - sx(o, "y0"), sx(o, "x1") - sx(q, "x1"), sx(o, "y1") - sx(q, "y1")];
        if (t[0] > 0.05 && t.every((v) => Math.abs(v - t[0]) < 0.01)) {
          consts = { len: sx(o, "x1") - sx(o, "x0"), w: sx(o, "y1") - sx(o, "y0"), h: snapv(big.z1) - snapv(big.z0), th: t[0], r: o.kind === "round" ? o.r : 0 };
          break;
        }
      }
    }
  }
  const shape = (st) => {
    const c = circleOf(st.pts);
    if (c) { const d = dOf(c); return `translate([${num(c.cx)}, ${num(c.cy)}]) circle(d = ${names.get(d) || num(d)}, $fn = ${Math.max(16, c.n)});`; }
    return `polygon([${st.pts.map((p) => `[${num(p[0])},${num(p[1])}]`).join(",")}]);`;
  };
  const out = [];
  out.push(`// ${name}: recovered from an STL. Each outline is one piece standing over a range of heights; the pieces`);
  out.push(`// at one nesting level are joined, and the next level down is cut out of them (a box minus its cavity).`);
  out.push(`// Exact where the sides are vertical. Check it against the original before you rely on it.`);
  if (axis !== 2) out.push(`// The part is built standing along ${"XY"[axis]}, then turned into place by multmatrix.`);
  for (const [d, v] of names) out.push(`${v} = ${num(d)};   // a diameter used ${cnt.get(d)} times`);
  if (consts) out.push(`len = ${num(consts.len)}; w = ${num(consts.w)}; h = ${num(consts.h)};   // the box\nth = ${num(consts.th)};${consts.r ? ` r = ${num(consts.r)};` : ""}   // its wall${consts.r ? " and corner radius" : ""}`);
  // One group per (height range): the pieces that share it go inside one linear_extrude.
  const group = (list, pad) => {
    const keys = [...new Set(list.map((st) => num(st.z0) + "|" + num(st.z1)))], lines = [];
    for (const key of keys) {
      const g = list.filter((st) => num(st.z0) + "|" + num(st.z1) === key);
      const flat = g.filter((st) => !st.taper), slopes = g.filter((st) => st.taper), z0 = g[0].z0, h = snapv(g[0].z1) - snapv(g[0].z0);
      const prims = flat.map((st) => [st, primitiveOf(st.pts)]), plain = prims.filter(([, q]) => !q).map(([st]) => st);
      if (flat.length) lines.push(`${pad}// z ${num(z0)} to ${num(g[0].z1)}`);
      // The same shape in several places is written once, with a list of where.
      const sets = new Map();
      for (const [, q] of prims) if (q) { const k = primKey(q, h); (sets.get(k) || sets.set(k, []).get(k)).push(q); }
      for (const qs of sets.values()) {
        if (qs.length === 1) { lines.push(`${pad}${primCode(qs[0], z0, h, names, null, consts)}`); continue; }
        lines.push(`${pad}for (p = [${qs.map((q) => { const [x, y] = primAt(q); return `[${num(x)}, ${num(y)}]`; }).join(", ")}])`, `${pad}  ${primCode(qs[0], z0, h, names, "p[0], p[1]", consts)}`);
      }
      if (plain.length) {
        lines.push(`${pad}${Math.abs(z0) < 1e-9 ? "" : `translate([0, 0, ${num(z0)}]) `}linear_extrude(height = ${num(h)}) union() {`);
        for (const st of plain) lines.push(`${pad}  ${shape(st)}`);
        lines.push(`${pad}}`);
      }
      const rectish = (l) => l.every((p, i) => { const q = l[(i + 1) % l.length]; return Math.abs(p[0] - q[0]) < 2e-3 || Math.abs(p[1] - q[1]) < 2e-3; });
      const boxOf = (l) => { const xs = l.map((p) => p[0]), ys = l.map((p) => p[1]); return { x: snapv(Math.min(...xs)), y: snapv(Math.min(...ys)), w: snapv(Math.max(...xs)) - snapv(Math.min(...xs)), d: Math.max(0.001, snapv(Math.max(...ys)) - snapv(Math.min(...ys))) }; };
      const rectSlopes = slopes.filter((st) => rectish(st.pts) && rectish(st.top)), otherSlopes = slopes.filter((st) => !rectSlopes.includes(st));
      // Slopes of one shape, even mirrored (a tab on each side of a box), are written once. A mirror is only taken about the
      // slope's thin bottom edge, where flipping moves nothing.
      const shapes = new Map();
      for (const st of rectSlopes) {
        const A = boxOf(st.pts), B = boxOf(st.top);
        let rx = B.x - A.x, ry = B.y - A.y, sx = 1, sy = 1;
        if (A.w < 0.01 && rx + B.w / 2 < 0) { sx = -1; rx = -(rx + B.w); }
        if (A.d < 0.01 && ry + B.d / 2 < 0) { sy = -1; ry = -(ry + B.d); }
        const k = [A.w, A.d, rx, ry, B.w, B.d].map(num).join("|");
        (shapes.get(k) || shapes.set(k, []).get(k)).push({ st, A, B, rx, ry, sx, sy });
      }
      const tiny = (v) => (v < 0.01 ? "0.001" : num(v));
      for (const list2 of shapes.values()) {
        const { st, A, B, rx, ry } = list2[0], many = list2.length > 1, hz = num(st.z1 - st.z0 - 0.001);
        lines.push(`${pad}// sloped, z ${num(st.z0)} to ${num(st.z1)}: the hull of its bottom and top outline`);
        if (many) {
          const flips = list2.some((e) => e.sx < 0 || e.sy < 0);
          lines.push(`${pad}for (p = [${list2.map((e) => `[${num(e.A.x)}, ${num(e.A.y)}${flips ? `, ${e.sx}, ${e.sy}` : ""}]`).join(", ")}])`);
          lines.push(`${pad}  translate([p[0], p[1], ${num(st.z0)}]) ${flips ? "scale([p[2], p[3], 1]) " : ""}hull() {`, `${pad}    cube([${num(A.w)}, ${tiny(A.d)}, 0.001]);`, `${pad}    translate([${num(rx)}, ${num(ry)}, ${hz}]) cube([${num(B.w)}, ${tiny(B.d)}, 0.001]);`, `${pad}  }`);
        } else {
          lines.push(`${pad}hull() {`, `${pad}  translate([${num(A.x)}, ${num(A.y)}, ${num(st.z0)}]) cube([${num(A.w)}, ${tiny(A.d)}, 0.001]);`, `${pad}  translate([${num(B.x)}, ${num(B.y)}, ${num(st.z1 - 0.001)}]) cube([${num(B.w)}, ${tiny(B.d)}, 0.001]);`, `${pad}}`);
        }
      }
      for (const st of otherSlopes) {
        const pl = (l) => `polygon([${l.map((p) => `[${num(p[0])},${num(p[1])}]`).join(",")}]);`;
        lines.push(`${pad}// sloped, z ${num(st.z0)} to ${num(st.z1)}: the hull of its bottom and top outline`);
        lines.push(`${pad}hull() {`, `${pad}  translate([0, 0, ${num(st.z0)}]) linear_extrude(height = 0.001) ${pl(st.pts)}`, `${pad}  translate([0, 0, ${num(st.z1 - 0.001)}]) linear_extrude(height = 0.001) ${pl(st.top)}`, `${pad}}`);
      }
    }
    return lines;
  };
  const maxDepth = Math.max(...stacks.map((st) => st.depth));
  const levelCode = (k) => {
    const mine = stacks.filter((st) => st.depth === k), cut = stacks.filter((st) => st.depth === k + 1);
    const l = [];
    if (!cut.length) return group(mine, "  ");
    l.push("  difference() {", "    union() {", ...group(mine, "      "), "    }", "    // cut out:", "    union() {", ...group(cut, "      "), "    }", "  }");
    return l;
  };
  const dz = (b) => names.get(Math.round(b.r * 200) / 100) || num(b.r * 2);
  if (holesZ.length) out.push(`// round holes straight through: [x, y, diameter, bottom, length]`, `holes_z = [${holesZ.map((b) => `\n  [${num(b.cu)}, ${num(b.cv)}, ${dz(b)}, ${num(b.s0 - 0.01)}, ${num(b.s1 - b.s0 + 0.02)}]`).join(",")}\n];`);
  if (axis !== 2) out.push(`multmatrix(${PERM[axis].back})`);
  out.push(holesZ.length ? "difference() {" : "union() {");
  if (holesZ.length) out.push("  union() {");
  for (let k = 0; k <= maxDepth; k += 2) out.push(...levelCode(k).map((l) => (holesZ.length ? "  " : "") + l));
  if (holesZ.length) out.push("  }", "  for (h = holes_z) translate([h[0], h[1], h[3]]) cylinder(d = h[2], h = h[4]);");
  out.push("}");
  SNAP = 0;
  let code = out.join("\n") + "\n";
  if (code.includes("rbox(")) code = code.replace(/\n(multmatrix|union\(\) \{|difference\(\) \{|\/\/ round holes)/, "\n// a box with rounded vertical corners, like cube() with a radius\nmodule rbox(size, r, fn = 24) {\n  hull() for (x = [r, size[0] - r], y = [r, size[1] - r])\n    translate([x, y, 0]) cylinder(r = r, h = size[2], $fn = fn);\n}\n\n$1");
  return { code, layers: stacks.length, circles: [...cnt.values()].reduce((a, b) => a + b, 0), axis };
}


// Points of an outline that lie on a bore's wall are where the bore bites an edge: dropping them lets the edge run straight across.
const onBores = (bores, z) => (pt) => bores.some((b) => {
  const c = [b.cu * b.u[0] + b.cv * b.v[0], b.cu * b.u[1] + b.cv * b.v[1], b.cu * b.u[2] + b.cv * b.v[2]];
  return Math.abs(Math.hypot(...cross([pt[0] - c[0], pt[1] - c[1], z - c[2]], b.n)) - b.r) < 0.03 * b.r + 0.01;
});

// Drops the points of a loop that lie on a bore, but keeps the first and last of each run so the edge reaches both ends.
function stripLoop(l, on) {
  const m = l.map(on);
  if (m.every(Boolean)) return [];
  return l.filter((pt, i) => !m[i] || !m[(i + l.length - 1) % l.length] !== !m[(i + 1) % l.length] || !m[(i + l.length - 1) % l.length] || !m[(i + 1) % l.length]);
}

// ---- phase 3: a tilted plate, with its bores ----
// Finds a slab (two parallel faces, a few mm apart, tilted off the axes), the round bores that run along its
// normal, and the stepped block it sits on. The block is cut in Z layers; the plate's top plane trims it.
const dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
const cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
const unit = (v) => { const n = Math.hypot(...v); return v.map((x) => x / n); };

function faceInfo(mesh) {
  return mesh.faces.map(([a, b, c]) => {
    const p = mesh.points[a], q = mesh.points[b], r = mesh.points[c];
    const nn = cross([q[0] - p[0], q[1] - p[1], q[2] - p[2]], [r[0] - p[0], r[1] - p[1], r[2] - p[2]]);
    const ar = Math.hypot(...nn) / 2;
    return { n: nn.map((x) => x / (2 * ar)), area: ar, p };
  });
}

function findSlab(mesh, info) {
  const groups = new Map();
  info.forEach((f) => {
    const m = Math.max(...f.n.map(Math.abs));
    if (f.n[2] < 0.1 || m > 0.98) return;
    const key = f.n.map((x) => x.toFixed(2)).join(",") + "|" + Math.round(dot(f.n, f.p) / 0.1);
    const g = groups.get(key) || { area: 0, n: f.n, d: dot(f.n, f.p) }; g.area += f.area; groups.set(key, g);
  });
  const seed = [...groups.values()].sort((a, b) => b.area - a.area)[0];
  if (!seed) return null;
  const n = unit(seed.n), top = [];
  info.forEach((f, i) => { if (dot(f.n, n) > 0.9995 && Math.abs(dot(n, f.p) - seed.d) < 0.15) top.push(i); });
  const bot = new Map();
  info.forEach((f) => { if (dot(f.n, n) < -0.9995) { const k = Math.round(dot(n, f.p) / 0.1); const g = bot.get(k) || { area: 0, d: 0, w: 0 }; g.area += f.area; g.d += dot(n, f.p) * f.area; bot.set(k, g); } });
  const below = [...bot.values()].filter((g) => g.d / g.area < seed.d - 0.5 && seed.d - g.d / g.area < 40).sort((a, b) => b.area - a.area)[0];
  if (!below) return null;
  const d = top.reduce((s, i) => s + dot(n, info[i].p) * info[i].area, 0) / top.reduce((s, i) => s + info[i].area, 0);
  const t = d - below.d / below.area;
  const big = Math.max(...stats(mesh).size);
  if (t > 0.15 * big) return null;   // a thick wedge, not a plate
  const u = unit(cross([0, 0, 1], n)), v = cross(n, u);
  // The top face's outer edge: boundary edges of the face set, chained.
  const dir = new Map(), seen = new Set(top);
  const has = new Set();
  for (const i of top) for (let k = 0; k < 3; k++) has.add(mesh.faces[i][k] + "," + mesh.faces[i][(k + 1) % 3]);
  for (const i of top) for (let k = 0; k < 3; k++) {
    const a = mesh.faces[i][k], b = mesh.faces[i][(k + 1) % 3];
    if (!has.has(b + "," + a)) { if (dir.has(a)) return null; dir.set(a, b); }
  }
  const loops = [], used = new Set();
  for (const s0 of dir.keys()) {
    if (used.has(s0)) continue;
    const l = []; let k = s0;
    while (!used.has(k)) { used.add(k); l.push(k); k = dir.get(k); if (k === undefined) return null; }
    if (k !== s0) return null;
    loops.push(l);
  }
  const uvOf = (i) => { const p = mesh.points[i]; return [dot(p, u), dot(p, v)]; };
  const outer = loops.map((l) => ({ l, a: Math.abs(area(l.map(uvOf))) })).sort((a, b) => b.a - a.a)[0];
  if (!outer) return null;
  // the outline in 3D, simplified in the plane
  const flat = simplifyLoop(outer.l.map(uvOf), 1e-3);
  const pts3 = flat.map(([x, y]) => { const s0 = d; return [x * u[0] + y * v[0] + s0 * n[0], x * u[1] + y * v[1] + s0 * n[1], x * u[2] + y * v[2] + s0 * n[2]]; });
  return { n, d, t, u, v, outline: pts3 };
}

// Round walls parallel to the normal: connected sets of triangles whose points sit on a circle around an axis along n.
function findBores(mesh, info, slab, principal = false) {
  const { n, u, v } = slab, idx = [];
  info.forEach((f, i) => { if (Math.abs(dot(f.n, n)) < 0.03 && Math.max(...f.n.map(Math.abs)) < 0.98) idx.push(i); });
  const parent = new Map(), find = (x) => { while (parent.get(x) !== x) { parent.set(x, parent.get(parent.get(x))); x = parent.get(x); } return x; };
  for (const i of idx) for (const k of mesh.faces[i]) if (!parent.has(k)) parent.set(k, k);
  for (const i of idx) { const [a, b, c] = mesh.faces[i]; parent.set(find(a), find(b)); parent.set(find(b), find(c)); }
  const comps = new Map();
  for (const i of idx) { const r = find(mesh.faces[i][0]); (comps.get(r) || comps.set(r, []).get(r)).push(i); }
  const zmin = Math.min(...mesh.points.map((p) => p[2]));
  const big = Math.max(...stats(mesh).size) / 4;   // a bore wider than a quarter of the part is a bad fit, not a bore
  const out = [];
  for (const fs of comps.values()) {
    if (fs.length < 8) continue;
    const vs = [...new Set(fs.flatMap((i) => mesh.faces[i]))].map((k) => mesh.points[k]);
    const uv = vs.map((p) => [dot(p, u), dot(p, v)]), ss = vs.map((p) => dot(p, n));
    // Least-squares circle (also right for an arc: a bore wall is often cut open by the block's own faces).
    const mu = uv.reduce((a, p) => a + p[0], 0) / uv.length, mv = uv.reduce((a, p) => a + p[1], 0) / uv.length;
    let suu = 0, suv = 0, svv = 0, suuu = 0, svvv = 0, suvv = 0, svuu = 0;
    for (const [x, y] of uv) { const a = x - mu, b = y - mv; suu += a * a; suv += a * b; svv += b * b; suuu += a * a * a; svvv += b * b * b; suvv += a * b * b; svuu += b * a * a; }
    const det = suu * svv - suv * suv;
    if (Math.abs(det) < 1e-9) continue;
    const ca = (0.5 * (suuu + suvv) * svv - 0.5 * (svvv + svuu) * suv) / det, cb = (0.5 * (svvv + svuu) * suu - 0.5 * (suuu + suvv) * suv) / det;
    const cu = mu + ca, cv = mv + cb;
    const rs = uv.map((p) => Math.hypot(p[0] - cu, p[1] - cv)), r = rs.reduce((a, b) => a + b, 0) / rs.length;
    if (!(r > 0.3) || r > big || Math.max(...rs.map((x) => Math.abs(x - r))) / r > 0.02) continue;
    // A hole's wall faces the axis; a rounded corner or a pin faces away from it. Only holes are bores.
    let face = 0;
    for (const i of fs) {
      const ps = mesh.faces[i].map((k) => mesh.points[k]), pu = ps.reduce((q, x) => q + dot(x, u), 0) / 3 - cu, pv = ps.reduce((q, x) => q + dot(x, v), 0) / 3 - cv;
      face += (dot(info[i].n, u) * pu + dot(info[i].n, v) * pv) * info[i].area;
    }
    if (face >= 0) continue;
    const s0 = Math.min(...ss), s1 = Math.max(...ss);
    // Does the lower end leave through the bottom of the part? Then the bore goes on past it.
    const exits = vs.some((p, k) => ss[k] < s0 + 0.01 && p[2] < zmin + 0.01);
    const angs = uv.map((q) => Math.atan2(q[1] - cv, q[0] - cu)).sort((a, b) => a - b);
    let gap = angs[0] + 2 * Math.PI - angs[angs.length - 1];
    for (let i = 1; i < angs.length; i++) gap = Math.max(gap, angs[i] - angs[i - 1]);
    out.push({ cu, cv, r, s0, s1, exits, n, u, v, cover: 360 - (gap * 180) / Math.PI });
  }
  if (!principal) return out;
  // A wall along a principal axis loses its axis-aligned facets above, so one hole can arrive as several arcs: merge them.
  const merged = [];
  for (const b of out) {
    const m = merged.find((x) => Math.hypot(x.cu - b.cu, x.cv - b.cv) < 0.3 && Math.abs(x.r - b.r) < 0.15 && x.s0 <= b.s1 + 0.5 && b.s0 <= x.s1 + 0.5);
    if (m) { m.s0 = Math.min(m.s0, b.s0); m.s1 = Math.max(m.s1, b.s1); m.exits = m.exits || b.exits; m.cover = Math.min(360, m.cover + b.cover); } else merged.push({ ...b });
  }
  return merged;
}

// The block: Z layers between horizontal faces, each sampled just above its floor (where the plate's top plane
// has trimmed it least), then rebuilt from its straight edges only. Edges that belong to the plate or a bore are
// ignored, so what is left is a rectilinear outline (boxes with notches) plus the holes that run straight up.
const near = (a, b, t = 0.01) => Math.abs(a - b) < t;
function clusterSorted(vals, tol = 0.01) { const out = []; for (const v of vals.sort((a, b) => a - b)) if (!out.length || v - out[out.length - 1] > tol) out.push(v); return out; }
const slot = (arr, v) => arr.findIndex((x) => near(x, v, 0.02));

// Returns [outlines], each a closed list of [x,y] (counter-clockwise = material, clockwise = hole), or null.
function rectilinearOutline(loops) {
  const xs = [], ys = [];
  for (const l of loops) for (let i = 0; i < l.length; i++) {
    const p = l[i], q = l[(i + 1) % l.length], dx = q[0] - p[0], dy = q[1] - p[1];
    if (Math.hypot(dx, dy) < 0.5) continue;
    if (Math.abs(dy) < 2e-3) ys.push((p[1] + q[1]) / 2); else if (Math.abs(dx) < 2e-3) xs.push((p[0] + q[0]) / 2);
  }
  const X = clusterSorted(xs), Y = clusterSorted(ys);
  if (X.length < 2 || Y.length < 2) return null;
  const solidLoops = loops.filter((l) => !circleOf(l));
  const solid = (i, j) => { const pt = [(X[i] + X[i + 1]) / 2, (Y[j] + Y[j + 1]) / 2]; return solidLoops.filter((l) => inside(pt, l)).length % 2 === 1; };
  const edges = new Map();   // "i,j>k,l" -> [i,j,k,l]
  const add = (a, b, c, d) => { const rev = c + "," + d + ">" + a + "," + b; if (edges.has(rev)) edges.delete(rev); else edges.set(a + "," + b + ">" + c + "," + d, [a, b, c, d]); };
  for (let i = 0; i + 1 < X.length; i++) for (let j = 0; j + 1 < Y.length; j++) if (solid(i, j)) { add(i, j, i + 1, j); add(i + 1, j, i + 1, j + 1); add(i + 1, j + 1, i, j + 1); add(i, j + 1, i, j); }
  const out = new Map();
  for (const e of edges.values()) { const k = e[0] + "," + e[1]; (out.get(k) || out.set(k, []).get(k)).push(e); }
  const used = new Set(), res = [];
  for (const [k0, list] of out) for (const e0 of list) {
    if (used.has(e0)) continue;
    const loop = []; let e = e0;
    while (e && !used.has(e)) { used.add(e); loop.push([X[e[0]], Y[e[1]]]); const nk = e[2] + "," + e[3]; e = (out.get(nk) || []).find((x) => !used.has(x)); }
    const l = simplifyLoop(loop, 1e-9);
    if (l.length >= 3) res.push(l);
  }
  return res.length ? res : null;
}

function blockLayers(mesh, info, bores, slab) {
  const zs = [...new Set(info.filter((f) => Math.abs(f.n[2]) > 0.999 && f.area > 0.01).map((f) => Math.round(f.p[2] / 0.01) * 0.01))].sort((a, b) => a - b);
  const zz = []; for (const z of zs) if (!zz.length || z - zz[zz.length - 1] > 0.05) zz.push(z);
  if (zz.length < 2) return { error: "no flat floors to cut layers between" };
  const onBore = (z) => (pt) => bores.some((b) => {
    const c = [b.cu * b.u[0] + b.cv * b.v[0], b.cu * b.u[1] + b.cv * b.v[1], b.cu * b.u[2] + b.cv * b.v[2]];
    const w = cross([pt[0] - c[0], pt[1] - c[1], z - c[2]], b.n);
    return Math.abs(Math.hypot(...w) - b.r) < 0.03 * b.r + 0.01;
  });
  const strip = (loops, z) => loops.map((l) => stripLoop(l, onBore(z)));
  const raw = [], clean = [];
  for (let i = 0; i + 1 < zz.length; i++) {
    const e = Math.min(0.05, (zz[i + 1] - zz[i]) / 4);
    const lo = sliceLoops(mesh, zz[i] + e), hi = sliceLoops(mesh, zz[i + 1] - e);
    if (!lo || !hi) return { error: "the mesh has holes in it" };
    // (bites a bore makes in the outline are dropped, so the edge runs straight across; the bore is cut out afterwards)
    const loA = strip(lo, zz[i] + e).map((l) => simplifyLoop(l)).filter((l) => l.length >= 3), A = section(loA), B = section(strip(hi, zz[i + 1] - e));
    // Holes that do not run straight up through the layer belong to a bore and are not part of the block.
    const holes = A.filter((s) => s.depth % 2 && B.some((o) => o.depth % 2 && sameSection([s], [o], 0.05))).map((s) => s.pts);
    const outline = !slab ? null : rectilinearOutline(A.filter((s) => s.depth % 2 === 0 || !circleOf(s.pts)).map((s) => s.pts));
    raw.push({ z0: zz[i], z1: zz[i + 1], sec: A.filter((s) => s.depth % 2 === 0 || holes.includes(s.pts)) });
    // No straight edges at all (a patch the plate's planes have cut at an angle): keep the section as it is.
    const asIs = A.filter((s) => s.depth % 2 === 0 || holes.includes(s.pts)).map((s) => { const l = s.pts.slice(); return (area(l) > 0) === (s.depth % 2 === 0) ? l : l.reverse(); });
    clean.push(outline ? { z0: zz[i], z1: zz[i + 1], outline, holes: holes.filter((h) => circleOf(h)).map((h) => circleOf(h)) } : asIs.length ? { z0: zz[i], z1: zz[i + 1], outline: asIs, holes: [] } : null);
  }
  if (clean.every((c) => !c)) return { error: "the block is empty" };
  const layers = [];
  for (const L of clean) {
    if (!L) continue;
    const last = layers[layers.length - 1], key = JSON.stringify([L.outline, L.holes.map((h) => [h.cx, h.cy, h.r].map((x) => Math.round(x * 100)))]);
    if (last && Math.abs(last.z1 - L.z0) < 1e-9 && last.key === key) last.z1 = L.z1; else layers.push({ ...L, key });
  }
  return { layers };
}

// Bores that share an axis are one screw: the narrow hole through the plate, the wide bore under it.
function groupScrews(bores, slab) {
  const groups = [];
  for (const b of bores) {
    const g = groups.find((x) => Math.hypot(x.cu - b.cu, x.cv - b.cv) < 1.5);
    if (g) g.parts.push(b); else groups.push({ cu: b.cu, cv: b.cv, parts: [b] });
  }
  const topS = slab.d, botS = slab.d - slab.t;
  return groups.map((g) => {
    const hole = g.parts.filter((b) => b.s1 > botS + 0.5).sort((a, b) => a.r - b.r)[0];
    const bore = g.parts.filter((b) => b.s1 <= botS + 0.5).sort((a, b) => b.r - a.r)[0];
    const at = hole || bore;   // the hole through the plate is a full circle, so its axis is the best fit
    return { cu: at.cu, cv: at.cv, hole, bore, rest: g.parts.filter((b) => b !== hole && b !== bore) };
  });
}


// A rectangle with one rectangular corner cut away (an L shape): six axis-aligned points, one of them (the inner corner) inside the box.
function notchOf(pts) {
  if (pts.length !== 6) return null;
  const e = 2e-3, xs = pts.map((p) => p[0]), ys = pts.map((p) => p[1]), x0 = Math.min(...xs), x1 = Math.max(...xs), y0 = Math.min(...ys), y1 = Math.max(...ys);
  if (!pts.every((p, i) => { const q = pts[(i + 1) % 6]; return Math.abs(p[0] - q[0]) < e || Math.abs(p[1] - q[1]) < e; })) return null;
  const onBox = (p) => (Math.abs(p[0] - x0) < e || Math.abs(p[0] - x1) < e) && (Math.abs(p[1] - y0) < e || Math.abs(p[1] - y1) < e);
  const inner = pts.filter((p) => Math.abs(p[0] - x0) > e && Math.abs(p[0] - x1) > e && Math.abs(p[1] - y0) > e && Math.abs(p[1] - y1) > e);
  if (inner.length !== 1 || pts.filter(onBox).length !== 3) return null;
  const [rx, ry] = inner[0], corner = [[x0, y0], [x1, y0], [x1, y1], [x0, y1]].find((c) => !pts.some((p) => Math.abs(p[0] - c[0]) < e && Math.abs(p[1] - c[1]) < e));
  return corner ? { kind: "notch", x0, y0, x1, y1, rx, ry, sx: corner[0] === x1 ? 1 : -1, sy: corner[1] === y1 ? 1 : -1 } : null;
}

// The tiers of a block as OpenSCAD lines, written the way a person would: a box (or rounded box) per tier, a corner cut out of
// it where the tier is an L shape, round holes cut straight through it, and the box's edges, the tier heights, the corner cuts
// and the hole positions as named variables. Numbers close to whole or half numbers print as those (snap), as in toLayers.
// holeSets(L): the round holes of a tier as [{ d: "text for the diameter", pts: [[x, y], ...] }], one entry per diameter.
function tierLines(layers, snap, holeSets, pad = "    ") {
  SNAP = snap;
  const poly = (l) => `polygon([${l.map((p) => `[${num(p[0])},${num(p[1])}]`).join(",")}]);`;
  const tiers = layers.map((L) => {
    const outer = L.outline.filter((l) => area(l) > 0), holes = L.outline.filter((l) => area(l) < 0), sets = holeSets(L);
    const base = outer.length === 1 && !holes.length ? (notchOf(outer[0]) || primitiveOf(outer[0])) : null;
    return { L, outer, holes, sets, base: base && base.kind !== "circle" ? base : null };
  });
  // One set of edge names when every box-like tier has the same footprint.
  const boxy = tiers.filter((t) => t.base && (t.base.kind === "rect" || t.base.kind === "notch"));
  const same = boxy.length > 0 && boxy.every((t) => ["x0", "x1", "y0", "y1"].every((k) => Math.abs(t.base[k] - boxy[0].base[k]) < 0.01));
  const vars = [];
  if (same) { const b = boxy[0].base; vars.push(`// the block: its overall size`, `x0 = ${num(b.x0)};  x1 = ${num(b.x1)};      // X extent`, `y0 = ${num(b.y0)};  y1 = ${num(b.y1)};      // Y extent`); }
  // Tier heights, when the tiers stand one on the next.
  const stacked = layers.length >= 2 && layers.every((L, i) => !i || Math.abs(L.z0 - layers[i - 1].z1) < 1e-6);
  const topName = (i) => `tier${i + 1}_top`;
  if (stacked) vars.push(`// where each tier ends`, ...layers.map((L, i) => `${topName(i)} = ${num(L.z1)};`));
  const zlo = (i, z0) => (stacked && i > 0 ? topName(i - 1) : num(z0));
  const high = (i, z0, h) => (!stacked ? num(h) : i === 0 ? (Math.abs(z0) < 1e-9 ? topName(0) : `${topName(0)} - ${num(z0)}`) : `${topName(i)} - ${topName(i - 1)}`);
  // Hole positions: the same list is named once.
  const seen = new Map(), unique = [];
  for (const t of tiers) for (const g of t.sets) { const k = g.d + "|" + g.pts.map((q) => `${num(q[0])},${num(q[1])}`).join(";"); if (!seen.has(k)) { seen.set(k, null); unique.push(k); } }
  unique.forEach((k, i) => seen.set(k, unique.length === 1 ? "vert_holes" : `vert_holes_${i + 1}`));
  const nameOfSet = (g) => seen.get(g.d + "|" + g.pts.map((q) => `${num(q[0])},${num(q[1])}`).join(";"));
  for (const t of tiers) for (const g of t.sets) {
    const nm = nameOfSet(g);
    if (!vars.some((x) => x.startsWith(nm + " ="))) vars.push(`${nm} = [${g.pts.map((q) => `[${num(q[0])}, ${num(q[1])}]`).join(", ")}];   // x, y of the round holes straight up through the block`);
  }
  const lines = []; let usedRbox = false, cuts = 0;
  const E = (k, v) => (same ? k : num(v));
  tiers.forEach((t, i) => {
    const { L, outer, holes, sets, base } = t, z0 = snapv(L.z0), h = snapv(L.z1) - snapv(L.z0);
    lines.push(`${pad}// z ${num(L.z0)} to ${num(L.z1)}`);
    const flat2d = sets.map((g) => `for (h = ${nameOfSet(g)}) translate(h) circle(d = ${g.d});`);
    if (base && (base.kind === "rect" || base.kind === "notch")) {
      const zl = zlo(i, z0), hi = high(i, z0, h), zb = zl === "0" ? "-1" : `${zl} - 1`;   // the cuts start 1 below the tier so nothing is left as a skin
      const parts = [`translate([${E("x0", base.x0)}, ${E("y0", base.y0)}, ${zl}]) cube([${same ? "x1 - x0" : num(base.x1 - base.x0)}, ${same ? "y1 - y0" : num(base.y1 - base.y0)}, ${hi}]);`];
      if (base.kind === "notch") {
        cuts++;
        const cx = `cut${cuts}_x`, cy = `cut${cuts}_y`;
        vars.push(`${cx} = ${num(base.rx)};  ${cy} = ${num(base.ry)};   // tier ${i + 1} (z ${num(L.z0)} to ${num(L.z1)}): removed where x ${base.sx > 0 ? ">" : "<"} ${cx} and y ${base.sy > 0 ? ">" : "<"} ${cy}`);
        const tx = base.sx > 0 ? cx : E("x0", base.x0) + " - 1", ty = base.sy > 0 ? cy : E("y0", base.y0) + " - 1";
        const w = base.sx > 0 ? `${E("x1", base.x1)} - ${cx} + 1` : `${cx} - ${E("x0", base.x0)} + 1`, d = base.sy > 0 ? `${E("y1", base.y1)} - ${cy} + 1` : `${cy} - ${E("y0", base.y0)} + 1`;
        parts.push(`translate([${tx}, ${ty}, ${zb}]) cube([${w}, ${d}, ${hi} + 2]);`);
      }
      for (const g of sets) parts.push(`for (h = ${nameOfSet(g)}) translate([h[0], h[1], ${zb}]) cylinder(d = ${g.d}, h = ${hi} + 2);`);
      if (parts.length === 1) lines.push(`${pad}${parts[0]}`);
      else lines.push(`${pad}difference() {`, ...parts.map((x) => `${pad}  ${x}`), `${pad}}`);
      return;
    }
    if (base && base.kind === "round" && !sets.length) { usedRbox = true; lines.push(`${pad}${primCode(base, L.z0, h, new Map())}`); return; }
    lines.push(`${pad}${stacked && i > 0 || Math.abs(z0) > 1e-9 ? `translate([0, 0, ${zlo(i, z0)}]) ` : ""}linear_extrude(height = ${high(i, z0, h)}) difference() {`);
    lines.push(outer.length === 1 ? `${pad}  ${poly(outer[0])}` : `${pad}  union() { ${outer.map(poly).join(" ")} }`);
    for (const l of holes) lines.push(`${pad}  ${poly(l)}`);
    for (const x of flat2d) lines.push(`${pad}  ${x}`);
    lines.push(`${pad}}`);
  });
  SNAP = 0;
  return { lines, vars, usedRbox };
}
const RBOX = "// a box with rounded vertical corners, like cube() with a radius\nmodule rbox(size, r, fn = 24) {\n  hull() for (x = [r, size[0] - r], y = [r, size[1] - r])\n    translate([x, y, 0]) cylinder(r = r, h = size[2], $fn = fn);\n}\n";

export function toTilted(mesh, name = "part") {
  const info = faceInfo(mesh), slab = findSlab(mesh, info);
  if (!slab) return { error: "No tilted plate was found." };
  const bores = findBores(mesh, info, slab);
  const bl = blockLayers(mesh, info, bores, slab);
  if (bl.error) return { error: "Tilted plate found, but " + bl.error + "." };
  const zmin = Math.min(...mesh.points.map((p) => p[2]));
  const { n, u, v } = slab, ext = 80, r2 = (x) => Math.round(x * 100) / 100;
  const pt = (cu, cv, s) => [0, 1, 2].map((k) => cu * u[k] + cv * v[k] + s * n[k]);
  const screws = groupScrews(bores, slab);
  // Names for the diameters that repeat.
  const common = (vals) => { const c = new Map(); for (const x of vals) c.set(r2(x), (c.get(r2(x)) || 0) + 1); return [...c].sort((a, b) => b[1] - a[1])[0]; };
  const holeD = common(screws.filter((s) => s.hole).map((s) => s.hole.r * 2)), boreD = common(screws.filter((s) => s.bore).map((s) => s.bore.r * 2));
  const vertD = common(bl.layers.flatMap((L) => L.holes.map((h) => h.r * 2)));
  const nm = (d, top) => (top && top[1] > 1 && near(d, top[0], 0.02) ? top[2] : num(d));
  const o = [];
  o.push(`// ${name}: recovered from an STL. A stepped block, trimmed by the top plane of a tilted plate, plus the plate`);
  o.push(`// itself and the screws: a narrow hole through the plate with a wide bore under it, both along the plate's normal.`);
  o.push(`// It is a starting point: check it against the original.`);
  o.push(`$fn = 48;`, `zmin = ${num(zmin)};   // nothing sits below this`, ``);
  if (holeD && holeD[1] > 1) o.push(`hole_d = ${num(holeD[0])};   // through the plate`);
  if (boreD && boreD[1] > 1) o.push(`bore_d = ${num(boreD[0])};   // under the plate`);
  if (vertD && vertD[1] > 1) o.push(`vert_d = ${num(vertD[0])};   // holes straight up through the block`);
  const names = [[holeD, "hole_d"], [boreD, "bore_d"], [vertD, "vert_d"]].map(([t, n2]) => (t && t[1] > 1 ? [t[0], t[1], n2] : null));
  if (names.some(Boolean)) o.push(``);
  o.push(`tilt_n  = [${n.map((x) => num(Math.round(x * 1e4) / 1e4)).join(", ")}];   // normal of the plate's top face`);
  o.push(`plate_t = ${num(slab.t)};   // plate thickness, along tilt_n`);
  o.push(`// the outline of the plate's top face (3D points, in order)`);
  o.push(`plate_top = [${slab.outline.map((p) => `[${num(p[0])},${num(p[1])},${num(p[2])}]`).join(", ")}];`);
  o.push(`// screws: [point on the plate's top face, hole diameter (0 = none), bore diameter (0 = none), bore length]`);
  o.push(`screws = [${screws.map((sc) => {
    const p = pt(sc.cu, sc.cv, slab.d), len = sc.bore ? sc.bore.s1 - sc.bore.s0 + 0.02 + (sc.bore.exits ? ext : 0) : 0;
    return `\n  [[${p.map((x) => num(x)).join(", ")}], ${sc.hole ? nm(sc.hole.r * 2, names[0]) : 0}, ${sc.bore ? nm(sc.bore.r * 2, names[1]) : 0}, ${num(len)}]`;
  }).join(",")}\n];`);
  o.push(``, `function unit(v) = v / norm(v);`, `t_hat = unit(tilt_n);`, `u_hat = unit(cross([0, 0, 1], t_hat));`, `v_hat = cross(t_hat, u_hat);`);
  o.push(`// Turn so local +Z points along tilt_n.`);
  o.push(`module to_tilt() {`, `  multmatrix([[u_hat[0], v_hat[0], t_hat[0], 0],`, `              [u_hat[1], v_hat[1], t_hat[1], 0],`, `              [u_hat[2], v_hat[2], t_hat[2], 0],`, `              [0, 0, 0, 1]]) children();`, `}`);
  o.push(`function uv(p) = [p * u_hat, p * v_hat];`, ``);
  o.push(`// the block, tier by tier`);
  o.push(`module block() {`, `  union() {`);
  const sets = (L) => { const circ = new Map(); for (const h of L.holes) { const k = nm(h.r * 2, names[2]); (circ.get(k) || circ.set(k, []).get(k)).push(h); } return [...circ].map(([d, hs]) => ({ d, pts: hs.map((h) => [h.cx, h.cy]) })); };
  const tiers = tierLines(bl.layers, Math.min(0.015, 0.0002 * Math.max(...stats(mesh).size)), sets, "    ");
  o.push(...tiers.lines);
  { const at = o.indexOf("// the block, tier by tier"); const pre = [...tiers.vars, ...(tiers.vars.length ? [""] : []), ...(tiers.usedRbox ? RBOX.split("\n") : [])]; if (pre.length) o.splice(at, 0, ...pre); }
  o.push(`  }`, `}`, ``);
  o.push(`// the plate: its top outline, ${num(slab.t)} mm thick, going down along -tilt_n`);
  o.push(`module plate() {`, `  p0 = plate_top[0];`, `  translate(p0) to_tilt() translate([0, 0, -plate_t])`, `    linear_extrude(plate_t) translate(-uv(p0)) polygon([for (p = plate_top) uv(p)]);`, `}`);
  o.push(`// everything above the plate's top plane`);
  o.push(`module above_plate() { translate(plate_top[0]) to_tilt() translate([-1000, -1000, 0]) cube([2000, 2000, 2000]); }`);
  o.push(`// one screw: the hole through the plate, the bore under it`);
  o.push(`module screw_cut(s) {`, `  translate(s[0]) to_tilt() {`, `    if (s[1] > 0) translate([0, 0, -plate_t - 0.01]) cylinder(d = s[1], h = plate_t + 1);`, `    if (s[2] > 0) translate([0, 0, -plate_t - s[3] + 0.01]) cylinder(d = s[2], h = s[3]);`, `  }`, `}`, ``);
  o.push(`intersection() {`, `  difference() {`, `    union() {`, `      difference() { block(); above_plate(); }`, `      plate();`, `    }`, `    for (s = screws) screw_cut(s);`, `  }`, `  translate([-1000, -1000, zmin]) cube([2000, 2000, 2000]);   // clip what the bores and plate push below the bed`, `}`);
  return { code: o.join("\n") + "\n", layers: bl.layers.length, bores: screws.length, tilt: n, thickness: slab.t };
}


// ---- a stacked body with round holes through it along the other axes ----
// Many parts are a Z extrusion (any outline) with holes drilled sideways. Slicing such a part at every hole-vertex
// height gives thousands of layers, so the holes are found first (as bores along X, Y or Z), their bites in the
// outline are straightened, and the layers are cut only where flat floors are.
export function toBored(mesh0, name = "part", axis = 2) {
  const mesh = axis === 2 ? mesh0 : { points: mesh0.points.map(PERM[axis].to), faces: mesh0.faces };
  const info = faceInfo(mesh), bases = [{ n: [1, 0, 0], u: [0, 1, 0], v: [0, 0, 1], k: "X" }, { n: [0, 1, 0], u: [1, 0, 0], v: [0, 0, 1], k: "Y" }];
  const bores = bases.flatMap((bs) => findBores(mesh, info, bs, true).map((b) => ({ ...b, k: bs.k })));
  if (!bores.length) return { error: "No round holes along the other axes were found." };
  const bl = blockLayers(mesh, info, bores, null);
  if (bl.error) return { error: bl.error };
  const r2 = (x) => Math.round(x * 100) / 100;
  const cnt = new Map();
  for (const b of bores) cnt.set(r2(b.r * 2), (cnt.get(r2(b.r * 2)) || 0) + 1);
  for (const L of bl.layers) for (const h of L.holes) cnt.set(r2(h.r * 2), (cnt.get(r2(h.r * 2)) || 0) + 1);
  const nameOf = new Map([...cnt].filter(([, n]) => n >= 2).sort((a, b) => a[0] - b[0]).map(([d]) => [d, "d_" + String(d).replace(".", "_")]));
  const dn = (d) => nameOf.get(r2(d)) || num(d);
  const o = [];
  o.push(`// ${name}: recovered from an STL. A stacked body with round holes drilled through it along the other axes.`);
  o.push(`// It is a starting point: check it against the original.`);
  if (axis !== 2) o.push(`// The part is built standing along ${"XY"[axis]}, then turned into place by multmatrix.`);
  o.push(`$fn = 48;`);
  for (const [d, v] of nameOf) o.push(`${v} = ${num(d)};   // a diameter used ${cnt.get(d)} times`);
  for (const k of ["X", "Y"]) {
    const bs = bores.filter((b) => b.k === k);
    if (!bs.length) continue;
    o.push(`// holes along ${k}: [${k === "X" ? "y, z" : "x, z"}, diameter, start, length]`);
    o.push(`holes_${k.toLowerCase()} = [${bs.map((b) => `\n  [${num(b.cu)}, ${num(b.cv)}, ${dn(b.r * 2)}, ${num(b.s0 - 0.01)}, ${num(b.s1 - b.s0 + 0.02)}]`).join(",")}\n];`);
  }
  o.push(``);
  if (axis !== 2) o.push(`multmatrix(${PERM[axis].back})`);
  o.push(`difference() {`, `  union() {`);
  const sets = (L) => { const g = new Map(); for (const h of L.holes) { const k = dn(h.r * 2); (g.get(k) || g.set(k, []).get(k)).push(h); } return [...g].map(([d, hs]) => ({ d, pts: hs.map((h) => [h.cx, h.cy]) })); };
  const tiers = tierLines(bl.layers, Math.min(0.015, 0.0002 * Math.max(...stats(mesh).size)), sets, "    ");
  o.push(...tiers.lines);
  { const at = o.findIndex((l) => l.startsWith("difference() {")); const pre = [...tiers.vars, ...(tiers.vars.length ? [""] : []), ...(tiers.usedRbox ? RBOX.split("\n") : [])]; if (pre.length) o.splice(at, 0, ...pre); }
  o.push(`  }`);
  if (bores.some((b) => b.k === "X")) o.push(`  for (h = holes_x) translate([h[3], h[0], h[1]]) rotate([0, 90, 0]) cylinder(d = h[2], h = h[4]);`);
  if (bores.some((b) => b.k === "Y")) o.push(`  for (h = holes_y) translate([h[0], h[3], h[1]]) rotate([-90, 0, 0]) cylinder(d = h[2], h = h[4]);`);
  o.push(`}`);
  return { code: o.join("\n") + "\n", layers: bl.layers.length, bores: bores.length, axis };
}

// Phase 2 when it works, then phase 3, the polyhedron when neither does.
export function convert(buf, name = "part") {
  const mesh = meshFromBuffer(buf), s = stats(mesh);
  const notes = [], cands = [];
  if (!mesh.faces.length) throw new Error("There are no triangles in this file.");
  const exactCode = toPolyhedron(mesh, name);
  if (!s.closedEnough) notes.push("The mesh is not watertight (it has gaps or doubled edges), so layers cannot be cut and a match score cannot be trusted.");
  else {
    // Phase 2 along whichever axis gives the fewest heights; the part may stand on its side.
    let best = null, first = null;
    for (const ax of [2, 0, 1]) {
      const r = toLayers(mesh, name, ax);
      if (r.error) { first = first || r.error; continue; }
      if (!best || r.layers < best.layers) best = { mode: "layers", code: r.code, layers: r.layers, circles: r.circles, axis: ax };
      if (best.layers <= 8) break;   // standing along Z (or the first axis that works) is plenty simple
    }
    // A plain stack of layers is the tidiest answer; when it needs many layers, the part probably has sideways holes
    // or a tilted plate, and the structured models below are tried as well.
    const simple = best && best.layers <= 12;
    if (best && simple) cands.push(best);
    if (!simple) {
      notes.push(first || `Stacked layers need ${best.layers} layers.`);
      for (const ax of [2, 0, 1]) { const b = toBored(mesh, name, ax); if (!b.error) { cands.push({ mode: "bored", code: b.code, layers: b.layers, bores: b.bores, circles: b.bores, axis: ax }); break; } }
      const t = toTilted(mesh, name);
      if (!t.error) cands.push({ mode: "tilted", code: t.code, layers: t.layers, bores: t.bores, circles: t.bores });
      if (best) cands.push(best);
    }
  }
  cands.push({ mode: "polyhedron", code: exactCode });   // always last: exact, but only a mesh
  return { ...cands[0], stats: s, notes, candidates: cands, exactCode };
}

// ---- checking the result ----
// Ray parity along +Z for many random points, against both meshes: IoU = in both / in either.
export function inside3(mesh, grid) {
  return (x, y, z) => {
    const cell = grid.cells[grid.cx(x) + grid.cy(y) * grid.n];
    let hits = 0;
    if (!cell) return false;
    for (const f of cell) {
      const [a, b, c] = mesh.faces[f], p = mesh.points[a], q = mesh.points[b], r = mesh.points[c];
      const d = (q[1] - r[1]) * (p[0] - r[0]) + (r[0] - q[0]) * (p[1] - r[1]);
      if (Math.abs(d) < 1e-12) continue;
      const l1 = ((q[1] - r[1]) * (x - r[0]) + (r[0] - q[0]) * (y - r[1])) / d;
      const l2 = ((r[1] - p[1]) * (x - r[0]) + (p[0] - r[0]) * (y - r[1])) / d, l3 = 1 - l1 - l2;
      if (l1 < 0 || l2 < 0 || l3 < 0) continue;
      if (l1 * p[2] + l2 * q[2] + l3 * r[2] > z) hits++;
    }
    return hits % 2 === 1;
  };
}
export function gridOf(mesh, min, max, n = 128) {
  const sx = (max[0] - min[0]) || 1, sy = (max[1] - min[1]) || 1;
  const cx = (x) => Math.min(n - 1, Math.max(0, Math.floor(((x - min[0]) / sx) * n))), cy = (y) => Math.min(n - 1, Math.max(0, Math.floor(((y - min[1]) / sy) * n)));
  const cells = new Array(n * n);
  mesh.faces.forEach((f, i) => {
    const ps = f.map((k) => mesh.points[k]);
    const x0 = cx(Math.min(...ps.map((p) => p[0]))), x1 = cx(Math.max(...ps.map((p) => p[0]))), y0 = cy(Math.min(...ps.map((p) => p[1]))), y1 = cy(Math.max(...ps.map((p) => p[1])));
    for (let y = y0; y <= y1; y++) for (let x = x0; x <= x1; x++) (cells[x + y * n] ||= []).push(i);
  });
  return { n, cells, cx, cy };
}
function rng(seed) { let a = seed; return () => { a |= 0; a = (a + 0x6d2b79f5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }

export function compare(bufA, bufB, samples = 50000) {
  const A = meshFromBuffer(bufA), B = meshFromBuffer(bufB), sa = stats(A), sb = stats(B);
  const bboxDiff = Math.max(...sa.min.map((v, k) => Math.abs(v - sb.min[k])), ...sa.max.map((v, k) => Math.abs(v - sb.max[k])));
  const out = { volumeA: sa.volume, volumeB: sb.volume, bboxDiff, sizeA: sa.size, sizeB: sb.size, watertight: sa.closedEnough && sb.closedEnough, iou: null };
  if (!out.watertight) return out;
  const min = sa.min.map((v, k) => Math.min(v, sb.min[k])), max = sa.max.map((v, k) => Math.max(v, sb.max[k]));
  const inA = inside3(A, gridOf(A, min, max)), inB = inside3(B, gridOf(B, min, max)), rnd = rng(12345);
  let both = 0, either = 0;
  for (let i = 0; i < samples; i++) {
    const x = min[0] + rnd() * (max[0] - min[0]), y = min[1] + rnd() * (max[1] - min[1]), z = min[2] + rnd() * (max[2] - min[2]);
    const a = inA(x, y, z), b = inB(x, y, z);
    if (a && b) both++;
    if (a || b) either++;
  }
  out.iou = either ? both / either : 1;
  return out;
}
