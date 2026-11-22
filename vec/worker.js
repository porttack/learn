/* Vectorizing worker: raster pixels in, SVG text and counts out. Uses imagetracer.js (public domain). */
importScripts('imagetracer.js');
var IT = self.ImageTracer;

function grays(n) {
  var p = [];
  for (var i = 0; i < n; i++) { var v = Math.round(255 * i / (n - 1)); p.push({ r: v, g: v, b: v, a: 255 }); }
  return p;
}

// The color that most of the image's border pixels are (the likely background).
function borderColor(d, w, h) {
  var count = {}, best = null, bestN = 0;
  function add(x, y) {
    var i = (y * w + x) * 4, k = (d[i] >> 5) + ',' + (d[i + 1] >> 5) + ',' + (d[i + 2] >> 5);
    var e = count[k] || (count[k] = { n: 0, r: 0, g: 0, b: 0 });
    e.n++; e.r += d[i]; e.g += d[i + 1]; e.b += d[i + 2];
    if (e.n > bestN) { bestN = e.n; best = e; }
  }
  for (var x = 0; x < w; x++) { add(x, 0); add(x, h - 1); }
  for (var y = 1; y < h - 1; y++) { add(0, y); add(w - 1, y); }
  return { r: best.r / best.n, g: best.g / best.n, b: best.b / best.n };
}

function nearest(pal, c) {
  var bi = 0, bd = 1e12;
  for (var i = 0; i < pal.length; i++) {
    var dr = pal[i].r - c.r, dg = pal[i].g - c.g, db = pal[i].b - c.b, dd = dr * dr + dg * dg + db * db;
    if (dd < bd) { bd = dd; bi = i; }
  }
  return bi;
}

function run(m) {
  var t0 = Date.now(), o = m.opts, w = m.width, h = m.height;
  var imgd = { width: w, height: h, data: new Uint8ClampedArray(m.buffer) };
  var d = imgd.data, i, dropIdx = -1;
  var t = {
    ltres: o.smooth, qtres: o.smooth, pathomit: o.specks, rightangleenhance: !!o.corners,
    roundcoords: o.decimals, strokewidth: 0, viewbox: true, scale: 1, linefilter: false,
    colorquantcycles: 3, mincolorratio: 0, blurradius: 0
  };
  if (o.mode === 'bw') {
    if (o.blur > 0) imgd = IT.blur(imgd, o.blur, 20), d = imgd.data;
    var dark = { r: 0, g: 0, b: 0, a: 255 }, light = { r: 255, g: 255, b: 255, a: 255 };
    for (i = 0; i < d.length; i += 4) {
      var lum = 0.299 * d[i] + 0.587 * d[i + 1] + 0.114 * d[i + 2];
      var isShape = o.invert ? lum >= o.threshold : lum < o.threshold;
      var v = isShape ? 0 : 255;
      d[i] = d[i + 1] = d[i + 2] = v; d[i + 3] = 255;
    }
    t.pal = [dark, light]; t.numberofcolors = 2; t.colorquantcycles = 1;
    dropIdx = 1; // the paper
  } else if (o.mode === 'gray') {
    for (i = 0; i < d.length; i += 4) {
      var g = Math.round(0.299 * d[i] + 0.587 * d[i + 1] + 0.114 * d[i + 2]);
      d[i] = d[i + 1] = d[i + 2] = g;
    }
    t.pal = grays(o.colors); t.numberofcolors = o.colors; t.blurradius = o.blur; t.blurdelta = 20; t.colorquantcycles = 1;
  } else {
    t.colorsampling = 2; t.numberofcolors = o.colors; t.blurradius = o.blur; t.blurdelta = 20;
  }
  var bg = (o.mode !== 'bw' && o.dropBg) ? borderColor(d, w, h) : null;
  var td = IT.imagedataToTracedata(imgd, t);
  if (bg) dropIdx = nearest(td.palette, bg);
  var shapes = 0, holes = 0, points = 0, used = 0;
  for (var k = 0; k < td.layers.length; k++) {
    if (k === dropIdx) { td.layers[k] = []; continue; }
    var L = td.layers[k];
    if (L.length) used++;
    for (var p = 0; p < L.length; p++) {
      if (L[p].isholepath) holes++; else shapes++;
      points += L[p].segments.length;
    }
  }
  var svg = IT.getsvgstring(td, t).replace(/ desc="[^"]*"/, '');
  // "evenodd" keeps holes open in every viewer and in OpenSCAD.
  svg = svg.replace(/<path /g, '<path fill-rule="evenodd" ');
  if (o.mm > 0) {
    svg = svg.replace('<svg viewBox="0 0 ' + w + ' ' + h + '"',
      '<svg width="' + o.mm + 'mm" height="' + (Math.round(o.mm * h / w * 1000) / 1000) + 'mm" viewBox="0 0 ' + w + ' ' + h + '"');
  }
  return { svg: svg, stats: { shapes: shapes, holes: holes, points: points, colors: used, bytes: svg.length, ms: Date.now() - t0 } };
}

self.onmessage = function (e) {
  try { var r = run(e.data); r.id = e.data.id; self.postMessage(r); }
  catch (err) { self.postMessage({ id: e.data.id, error: String(err && err.message || err) }); }
};
