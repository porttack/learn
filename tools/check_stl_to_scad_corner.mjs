// Renders the SCAD that stl-to-scad.js writes for real parts in the attic, in the real OpenSCAD engine, and scores it
// the way /stl/ does (tidiest version first, keep the first that matches 97%, else the best). Files that are not here are skipped.
// Run: node tools/check_stl_to_scad_corner.mjs
import fs from "node:fs";
import { createOpenSCAD } from "../openscad/engine/openscad.js";
import { convert, compare } from "../assets/js/stl-to-scad.js";

const FIXTURES = [   // file, the way it should be written, lowest acceptable IoU
  ["corner.stl", "tilted", 0.95],
  ["BoxBottom1.stl", "layers", 0.97],
  ["BR-102678-004_RevC.STL", "bored", 0.95],
];
let bad = 0;
for (const [file, mode, min] of FIXTURES) {
  const f = new URL("../attic/" + file, import.meta.url);
  if (!fs.existsSync(f)) { console.log("skipped:", file); continue; }
  const src = fs.readFileSync(f), r = convert(src, file);
  let best = null;
  for (const cand of r.candidates) {
    if (cand.mode === "polyhedron" && best && best.c.iou >= 0.9) break;
    const o = await createOpenSCAD({ print() {}, printErr() {} }), i = o.getInstance();
    i.FS.writeFile("/input.scad", cand.code);
    try { i.callMain(["/input.scad", "--backend=manifold", "--export-format=binstl", "-o", "/out.stl"]); } catch (e) { continue; }
    let out; try { out = i.FS.readFile("/out.stl"); } catch (e) { continue; }
    const c = compare(src, out);
    if (!best || (c.iou != null && c.iou > best.c.iou + 0.005)) best = { cand, c };
    if (c.iou >= 0.97) break;
  }
  const ok = best && best.cand.mode === mode && best.c.iou >= min && best.c.bboxDiff < 0.5;
  console.log(ok ? "ok  " : "FAIL", file, best ? `${best.cand.mode} IoU ${best.c.iou.toFixed(3)} (${best.cand.layers ?? "-"} layers)` : "nothing rendered");
  if (!ok) bad++;
}
process.exit(bad ? 1 : 0);
