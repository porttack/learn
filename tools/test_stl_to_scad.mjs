// Tests for assets/js/stl-to-scad.js. Run: node tools/test_stl_to_scad.mjs
import assert from "node:assert/strict";
import { parseStl, meshFromBuffer, stats, toPolyhedron, toLayers, convert, compare } from "../assets/js/stl-to-scad.js";

function binStl(tris) {   // tris: array of [[x,y,z]x3]
  const b = new ArrayBuffer(84 + 50 * tris.length), dv = new DataView(b);
  dv.setUint32(80, tris.length, true);
  tris.forEach((t, i) => t.forEach((p, j) => p.forEach((v, k) => dv.setFloat32(84 + 50 * i + 12 + 12 * j + 4 * k, v, true))));
  return b;
}
function box(x0, y0, z0, x1, y1, z1) {
  const v = (x, y, z) => [x ? x1 : x0, y ? y1 : y0, z ? z1 : z0];
  const q = (a, b, c, d) => [[a, b, c], [a, c, d]];
  return [...q(v(0,0,0), v(0,1,0), v(1,1,0), v(1,0,0)), ...q(v(0,0,1), v(1,0,1), v(1,1,1), v(0,1,1)),
    ...q(v(0,0,0), v(1,0,0), v(1,0,1), v(0,0,1)), ...q(v(1,0,0), v(1,1,0), v(1,1,1), v(1,0,1)),
    ...q(v(1,1,0), v(0,1,0), v(0,1,1), v(1,1,1)), ...q(v(0,1,0), v(0,0,0), v(0,0,1), v(0,1,1))];
}
function tube(ro, ri, h, n = 32) {   // a pipe with a round hole: outer and inner rings joined by triangles
  const P = (r, i, z) => [r * Math.cos((2 * Math.PI * i) / n), r * Math.sin((2 * Math.PI * i) / n), z], t = [];
  for (let i = 0; i < n; i++) {
    const j = (i + 1) % n;
    t.push([P(ro, i, 0), P(ro, j, 0), P(ro, j, h)], [P(ro, i, 0), P(ro, j, h), P(ro, i, h)]);          // outside
    t.push([P(ri, j, 0), P(ri, i, 0), P(ri, i, h)], [P(ri, j, 0), P(ri, i, h), P(ri, j, h)]);          // inside
    t.push([P(ri, i, h), P(ro, i, h), P(ro, j, h)], [P(ri, i, h), P(ro, j, h), P(ri, j, h)]);          // top
    t.push([P(ro, i, 0), P(ri, i, 0), P(ri, j, 0)], [P(ro, i, 0), P(ri, j, 0), P(ro, j, 0)]);          // bottom
  }
  return t;
}
let n = 0; const t = (name, fn) => { fn(); n++; console.log("ok", name); };

t("cube: weld, stats, watertight", () => {
  const m = meshFromBuffer(binStl(box(0, 0, 0, 10, 20, 30))), s = stats(m);
  assert.equal(m.points.length, 8); assert.equal(m.faces.length, 12);
  assert.ok(Math.abs(s.volume - 6000) < 1e-6); assert.ok(s.watertight); assert.deepEqual(s.size, [10, 20, 30]);
});
t("cube: polyhedron faces reversed", () => {
  const m = meshFromBuffer(binStl(box(0, 0, 0, 1, 1, 1)));
  const c = toPolyhedron(m); assert.match(c, /polyhedron\(/); assert.match(c, /volume 1 mm\^3/);
  assert.ok(m.faces[0].slice().reverse().join(",") && c.includes(`[${m.faces[0][2]},${m.faces[0][1]},${m.faces[0][0]}]`));
});
t("ascii stl reads the same", () => {
  const txt = "solid x\n" + box(0, 0, 0, 1, 1, 1).map((f) => "facet normal 0 0 0\nouter loop\n" + f.map((p) => `vertex ${p.join(" ")}`).join("\n") + "\nendloop\nendfacet").join("\n") + "\nendsolid";
  assert.equal(parseStl(new TextEncoder().encode(txt)).length, 12 * 9);
});
t("cube becomes one layer", () => {
  const r = convert(binStl(box(0, 0, 0, 10, 20, 30)));
  assert.equal(r.mode, "layers"); assert.equal(r.layers, 1); assert.match(r.code, /cube\(\[10, 20, 30\]\)/);
});
t("tube becomes one piece with a round hole through it", () => {
  const r = convert(binStl(tube(10, 3, 5)));
  assert.equal(r.mode, "layers"); assert.equal(r.layers, 1);
  assert.match(r.code, /holes_z = \[/); assert.ok((r.code.match(/cylinder\(d = 20/g) || []).length === 1, r.code);
});
t("two parts apart merge equal layers and names repeated holes", () => {
  const a = tube(10, 3, 5), b = tube(6, 3, 5).map((tr) => tr.map((p) => [p[0], p[1], p[2] + 10]));
  const r = convert(binStl([...a, ...b]));
  assert.equal(r.layers, 2); assert.match(r.code, /d_6 = 6;/);
});
t("non-watertight falls back to polyhedron with a note", () => {
  const r = convert(binStl(box(0, 0, 0, 1, 1, 1).slice(1)));
  assert.equal(r.mode, "polyhedron"); assert.ok(r.notes.length);
});
t("compare: same part scores ~1, different part scores low, gaps are reported", () => {
  const a = binStl(tube(10, 3, 5));
  assert.ok(compare(a, a).iou > 0.999);
  const c = compare(a, binStl(box(-10, -10, 0, 10, 10, 5)));
  assert.ok(c.iou < 0.95 && c.iou > 0.5, String(c.iou));
  assert.equal(compare(a, binStl(box(0, 0, 0, 1, 1, 1).slice(1))).iou, null);
});
console.log(n + " passed");
