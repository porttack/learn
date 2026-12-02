// Runs the STL to OpenSCAD conversion and the match check off the main thread (big meshes take a while).
import { convert, compare } from "/assets/js/stl-to-scad.js";
self.onmessage = (e) => {
  const d = e.data;
  try {
    if (d.op === "convert") self.postMessage({ op: "convert", ...convert(d.buf, d.name) });
    else if (d.op === "compare") self.postMessage({ op: "compare", ...compare(d.a, d.b) });
  } catch (err) { self.postMessage({ op: d.op, error: err && err.message ? err.message : String(err) }); }
};
