// Tests for assets/js/wormgen.js. Run: node tools/test_wormgen.mjs
// Renders the generated OpenSCAD in the site's own engine and checks that a worm and its wheel
// really mesh: the volume where they overlap must be (almost) nothing at several turns of the worm,
// while the wrong direction of turn overlaps a lot.
import assert from "node:assert/strict";
import { createOpenSCAD } from "../openscad/engine/openscad.js";
import { DEFAULTS, derive, buildScad } from "../assets/js/wormgen.js";

async function render(code) {
  const inst = (await createOpenSCAD({ print() {}, printErr() {} })).getInstance();
  inst.FS.writeFile("/input.scad", code);
  const rc = inst.callMain(["/input.scad", "--backend=manifold", "--export-format=binstl", "-o", "/out.stl"]);
  let stl = null; try { stl = inst.FS.readFile("/out.stl"); } catch (e) { /* nothing made */ }
  return { rc, stl };
}
function volume(stl) {
  if (!stl || stl.length <= 84) return 0;
  const dv = new DataView(stl.buffer, stl.byteOffset, stl.byteLength), n = dv.getUint32(80, true);
  let v = 0;
  for (let i = 0; i < n; i++) {
    const o = 84 + 50 * i + 12, p = [];
    for (let k = 0; k < 9; k++) p.push(dv.getFloat32(o + 4 * k, true));
    v += (p[0] * (p[4] * p[8] - p[5] * p[7]) - p[1] * (p[3] * p[8] - p[5] * p[6]) + p[2] * (p[3] * p[7] - p[4] * p[6])) / 6;
  }
  return Math.abs(v);
}
function zRange(stl) {
  const dv = new DataView(stl.buffer, stl.byteOffset, stl.byteLength), n = dv.getUint32(80, true);
  let lo = Infinity, hi = -Infinity;
  for (let i = 0; i < n; i++) for (let j = 0; j < 3; j++) { const z = dv.getFloat32(84 + 50 * i + 12 + 12 * j + 8, true); lo = Math.min(lo, z); hi = Math.max(hi, z); }
  return [lo, hi];
}
let n = 0; const t = async (name, fn) => { await fn(); n++; console.log("ok", name); };

await t("numbers", () => {
  const d = derive({ ...DEFAULTS });
  assert.equal(d.ratio, 30);
  assert.ok(Math.abs(d.center_distance - (7.5 + 22.5)) < 1e-9);
  assert.ok(Math.abs(d.lead_angle - Math.atan(Math.PI * 1.5 / (Math.PI * 15)) * 180 / Math.PI) < 1e-9);
  assert.ok(d.self_locking);
  assert.equal(derive({ ...DEFAULTS, wheel_width: 20 }).warnings.filter((w) => !/Printing hint/.test(w)).length, 1);
});

for (const part of ["worm", "wheel", "print", "assembly"]) {
  await t("renders " + part, async () => {
    const r = await render(buildScad({}, part));
    assert.equal(r.rc, 0);
    assert.ok(volume(r.stl) > 500);
  });
}

for (const part of ["worm_print", "wheel_print"]) {
  await t("prints " + part + " standing on the bed", async () => {
    const r = await render(buildScad({ hub_d: 12, hub_len: 4 }, part)), [lo, hi] = zRange(r.stl);
    assert.ok(Math.abs(lo) < 0.01, "lowest point " + lo);
    assert.ok(hi > 5);
    if (part === "worm_print") {   // the foot: a full disk on the bed, wider than the thread
      const flat = await render(buildScad({}, part).replace(/part = "[a-z_]+"/, 'part = "x"').replace(/\nif \(part == "worm"\)[\s\S]*$/, "\nintersection(){ worm_print(); translate([-100,-100,0]) cube([200,200,0.1]); }"));
      assert.ok(volume(flat.stl) > 3.14 * 9 * 9 * 0.05, "the foot is a solid disk on the bed");
    }
  });
}
await t("printing hints", () => {
  assert.ok(derive({ ...DEFAULTS }).warnings.some((w) => /supports there/.test(w)));
  assert.ok(!derive({ ...DEFAULTS, pressure_angle: 30, wheel_width: 6 }).warnings.some((w) => /Printing hint/.test(w)));
  assert.ok(derive({ ...DEFAULTS, wheel_width: 11 }).warnings.some((w) => /leans out/.test(w)));
});

const cases = [
  { wheel_teeth: 30, m: 1.5, worm_d: 15, pressure_angle: 30, wheel_width: 6 },
  { wheel_teeth: 20, m: 2, worm_d: 20, starts: 2, pressure_angle: 30, flange_h: 0 },
  { wheel_teeth: 24, m: 2, worm_d: 18 },
  { wheel_teeth: 24, m: 2, worm_d: 18, right_hand: false },
  { wheel_teeth: 25, m: 2, worm_d: 18, starts: 2, worm_len: 31 },
  { wheel_teeth: 25, m: 1.5, worm_d: 15, starts: 3, worm_len: 17, right_hand: false },
  { wheel_teeth: 25, m: 1.5, worm_d: 15, starts: 2, worm_len: 20, right_hand: false },
  { wheel_teeth: 31, m: 1, worm_d: 10, starts: 1, worm_len: 14, wheel_width: 5, worm_bore: 3, wheel_bore: 3, hub_d: 8, hub_len: 4 },
  { wheel_teeth: 24, m: 2, worm_d: 18, throat: false, wheel_width: 5 },
];
for (const c of cases) {
  await t("meshes " + JSON.stringify(c), async () => {
    const code = buildScad(c, "worm"), lib = code.slice(0, code.indexOf('if (part == "worm")'));
    const q = { ...DEFAULTS, ...c }, lh = !q.right_hand;
    const phase = (q.starts % 2 === 0 || lh) ? 180 / q.wheel_teeth : 0, dir = lh ? -1 : 1;
    const over = async (turn, wrong) => {
      const w = phase + (wrong ? -dir : dir) * turn * q.starts / q.wheel_teeth;
      const r = await render(lib + `intersection(){ rotate(${w}) wheel(); translate([a,0,0]) rotate([90,0,0]) rotate(${turn}) worm(); }`);
      return volume(r.stl);
    };
    for (const turn of [0, 40, 130]) { const o = await over(turn, false); console.log("   overlap", turn, o.toFixed(2)); assert.ok(o < 2, "overlap at " + turn + ": " + o.toFixed(2)); }
    assert.ok((await over(130, true)) > 5, "the wrong way should overlap");
  });
}
console.log(n + " passed");
