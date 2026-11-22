/* Vectorize: raster picture in, SVG out. Everything runs in this browser tab. */
(function () {
  'use strict';
  var $ = function (id) { return document.getElementById(id); };
  var img = null, imgName = 'picture', srcW = 0, srcH = 0, imgUrl = null;
  var worker = null, busy = false, jobId = 0, timer = null, lastSvg = '';
  var view = { x: 0, y: 0, k: 1 };

  // ---- controls ----
  var RANGES = ['threshold', 'colors', 'smooth', 'specks', 'blur', 'maxpx', 'ghost', 'decimals'];
  var PRESETS = {
    simple:   { smooth: 40, specks: 40, blur: 2, maxpx: 500, decimals: 0 },
    balanced: { smooth: 10, specks: 8,  blur: 0, maxpx: 800, decimals: 1 },
    detailed: { smooth: 2,  specks: 1,  blur: 0, maxpx: 1500, decimals: 2 }
  };
  function showOutputs() {
    RANGES.forEach(function (id) {
      var el = $(id), o = el.parentNode.querySelector('output'); if (!o) return;
      var v = +el.value;
      o.textContent = id === 'smooth' ? (v / 10).toFixed(1) : id === 'ghost' ? v + '%' : id === 'maxpx' ? v + ' px' : id === 'specks' ? v + ' pts' : v;
    });
    var m = $('mode').value;
    document.querySelectorAll('[data-m]').forEach(function (e) { e.hidden = e.getAttribute('data-m').split(' ').indexOf(m) < 0; });
  }
  function opts() {
    return {
      mode: $('mode').value, threshold: +$('threshold').value, invert: $('invert').checked, colors: +$('colors').value,
      dropBg: $('dropBg').checked, smooth: +$('smooth').value / 10, specks: +$('specks').value, blur: +$('blur').value,
      corners: $('corners').checked, decimals: +$('decimals').value, mm: Math.max(0, +$('mm').value || 0)
    };
  }
  document.querySelectorAll('aside input, aside select').forEach(function (el) {
    el.addEventListener('input', function () {
      showOutputs();
      if (el.id === 'outline') $('vsvg').classList.toggle('outline', el.checked);
      else if (el.id === 'ghost') $('ghostImg').style.opacity = el.value / 100;
      else schedule();
    });
  });
  document.querySelectorAll('[data-p]').forEach(function (b) {
    b.addEventListener('click', function () {
      var p = PRESETS[b.getAttribute('data-p')];
      Object.keys(p).forEach(function (k) { $(k).value = p[k]; });
      showOutputs(); schedule();
    });
  });

  // ---- loading a picture ----
  function setStatus(t) { $('status').textContent = t; }
  function loadFile(f) {
    if (!f || !/^image\//.test(f.type)) { setStatus('That file is not a picture.'); return; }
    var url = URL.createObjectURL(f);
    imgName = (f.name || 'picture').replace(/\.[^.]+$/, '') || 'picture';
    useUrl(url, f.name + ' (' + (f.size / 1024 | 0) + ' KB)');
  }
  function useUrl(url, label) {
    var im = new Image();
    im.onload = function () {
      if (imgUrl && imgUrl !== url) URL.revokeObjectURL(imgUrl);
      imgUrl = url; img = im; srcW = im.naturalWidth; srcH = im.naturalHeight;
      $('rimg').src = url; $('ghostImg').src = url;
      $('rimg').width = srcW; $('rimg').height = srcH; $('ghostImg').width = srcW; $('ghostImg').height = srcH;
      $('drop').hidden = true;
      setStatus(label + ', ' + srcW + ' × ' + srcH + ' px');
      fit(); trace();
    };
    im.onerror = function () { setStatus('That picture could not be read.'); };
    im.src = url;
  }
  $('openBtn').onclick = $('openBtn2').onclick = function () { $('file').click(); };
  $('file').onchange = function () { loadFile(this.files[0]); this.value = ''; };
  document.addEventListener('paste', function (e) {
    var items = (e.clipboardData && e.clipboardData.files) || [];
    if (items.length) loadFile(items[0]);
  });
  ['dragenter', 'dragover'].forEach(function (t) { document.addEventListener(t, function (e) { e.preventDefault(); $('pR').classList.add('over'); $('pL').classList.add('over'); }); });
  ['dragleave', 'drop'].forEach(function (t) { document.addEventListener(t, function (e) { e.preventDefault(); $('pR').classList.remove('over'); $('pL').classList.remove('over'); }); });
  document.addEventListener('drop', function (e) { if (e.dataTransfer.files.length) loadFile(e.dataTransfer.files[0]); });

  // A sample drawn on a canvas, so the tool can be tried with no file.
  $('sampleBtn').onclick = function () {
    var c = document.createElement('canvas'); c.width = 600; c.height = 450;
    var g = c.getContext('2d');
    var bgd = g.createLinearGradient(0, 0, 600, 450); bgd.addColorStop(0, '#fff7e0'); bgd.addColorStop(1, '#ffe0b0');
    g.fillStyle = bgd; g.fillRect(0, 0, 600, 450);
    g.fillStyle = '#c0392b'; g.beginPath(); g.arc(210, 230, 130, 0, 7); g.arc(210, 230, 70, 0, 7, true); g.fill();
    g.fillStyle = '#1b3a6b'; g.beginPath(); g.moveTo(330, 90); g.lineTo(560, 150); g.lineTo(500, 390); g.lineTo(380, 330); g.closePath(); g.fill();
    g.fillStyle = '#f7c948'; g.beginPath(); g.arc(450, 250, 40, 0, 7); g.fill();
    g.fillStyle = '#111'; g.font = 'bold 90px Helvetica, Arial, sans-serif'; g.fillText('VEC', 60, 420);
    c.toBlob(function (b) { imgName = 'sample'; useUrl(URL.createObjectURL(b), 'Sample picture'); });
  };

  // ---- tracing ----
  function schedule() { if (!img) return; clearTimeout(timer); timer = setTimeout(trace, 180); }
  function newWorker() {
    if (worker) worker.terminate();
    worker = new Worker('worker.js'); busy = false;
    worker.onmessage = function (e) {
      var m = e.data; if (m.id !== jobId) return; busy = false;
      if (m.error) { $('err').textContent = 'Could not trace: ' + m.error; return; }
      $('err').textContent = ''; show(m);
    };
    worker.onerror = function (e) { busy = false; $('err').textContent = 'The tracer failed: ' + (e.message || 'unknown error'); };
  }
  function trace() {
    if (!img) return;
    var s = Math.min(1, +$('maxpx').value / Math.max(srcW, srcH));
    var w = Math.max(1, Math.round(srcW * s)), h = Math.max(1, Math.round(srcH * s));
    var c = document.createElement('canvas'); c.width = w; c.height = h;
    var g = c.getContext('2d', { willReadFrequently: true });
    g.fillStyle = '#fff'; g.fillRect(0, 0, w, h); // see-through pixels count as paper
    g.drawImage(img, 0, 0, w, h);
    var px = g.getImageData(0, 0, w, h);
    if (busy || !worker) newWorker();
    busy = true; jobId++;
    setStatus('Tracing…');
    worker.postMessage({ id: jobId, width: w, height: h, buffer: px.data.buffer, opts: opts() }, [px.data.buffer]);
  }
  function show(m) {
    lastSvg = m.svg;
    var holder = $('vsvg'); holder.innerHTML = lastSvg;
    var svg = holder.firstChild, vb = svg.getAttribute('viewBox').split(' ');
    // Show the vector at the size of the original so both panes line up.
    svg.removeAttribute('width'); svg.removeAttribute('height');
    svg.setAttribute('width', srcW); svg.setAttribute('height', srcH);
    svg.setAttribute('preserveAspectRatio', 'none');
    holder.classList.toggle('outline', $('outline').checked);
    var s = m.stats;
    $('sShapes').textContent = s.shapes.toLocaleString(); $('sHoles').textContent = s.holes.toLocaleString();
    $('sPoints').textContent = s.points.toLocaleString(); $('sColors').textContent = s.colors;
    $('sSize').textContent = s.bytes < 1024 ? s.bytes + ' B' : s.bytes < 1048576 ? (s.bytes / 1024).toFixed(1) + ' KB' : (s.bytes / 1048576).toFixed(2) + ' MB';
    $('sTime').textContent = s.ms + ' ms';
    $('dlBtn').disabled = $('copyBtn').disabled = false;
    setStatus('Traced at ' + vb[2] + ' × ' + vb[3] + ' px');
  }

  // ---- saving ----
  $('dlBtn').onclick = function () {
    var a = document.createElement('a');
    a.href = URL.createObjectURL(new Blob(['<?xml version="1.0" encoding="UTF-8"?>\n' + lastSvg], { type: 'image/svg+xml' }));
    a.download = imgName + '.svg'; document.body.appendChild(a); a.click(); a.remove();
    setTimeout(function () { URL.revokeObjectURL(a.href); }, 1000);
  };
  $('copyBtn').onclick = function () {
    var done = function () { setStatus('SVG copied'); };
    if (navigator.clipboard) navigator.clipboard.writeText(lastSvg).then(done, function () { setStatus('Copy was blocked; use Download.'); });
  };

  // ---- shared pan and zoom ----
  function apply() {
    var t = 'translate(' + view.x + 'px,' + view.y + 'px) scale(' + view.k + ')';
    $('stL').style.transform = t; $('stR').style.transform = t;
  }
  function fit() {
    if (!srcW) return;
    var r = $('pL').getBoundingClientRect(), pad = 24;
    view.k = Math.min((r.width - pad) / srcW, (r.height - pad) / srcH);
    view.x = (r.width - srcW * view.k) / 2; view.y = (r.height - srcH * view.k) / 2; apply();
  }
  function zoomAt(px, py, f) {
    var k = Math.max(0.02, Math.min(80, view.k * f)); f = k / view.k;
    view.x = px - (px - view.x) * f; view.y = py - (py - view.y) * f; view.k = k; apply();
  }
  $('fitBtn').onclick = fit;
  $('oneBtn').onclick = function () { var r = $('pL').getBoundingClientRect(); view.k = 1; view.x = (r.width - srcW) / 2; view.y = (r.height - srcH) / 2; apply(); };
  ['pL', 'pR'].forEach(function (id) {
    var p = $(id), drag = null, pts = {}, pinch = 0;
    p.addEventListener('wheel', function (e) {
      e.preventDefault(); var r = p.getBoundingClientRect();
      zoomAt(e.clientX - r.left, e.clientY - r.top, Math.exp(-e.deltaY * (e.ctrlKey ? 0.01 : 0.0015)));
    }, { passive: false });
    p.addEventListener('pointerdown', function (e) {
      if (e.target.closest('button')) return;
      p.setPointerCapture(e.pointerId); pts[e.pointerId] = e;
      drag = { x: e.clientX - view.x, y: e.clientY - view.y }; p.classList.add('dragging'); pinch = 0;
    });
    p.addEventListener('pointermove', function (e) {
      if (!pts[e.pointerId]) return; pts[e.pointerId] = e;
      var ids = Object.keys(pts);
      if (ids.length === 2) {
        var a = pts[ids[0]], b = pts[ids[1]], d = Math.hypot(a.clientX - b.clientX, a.clientY - b.clientY), r = p.getBoundingClientRect();
        if (pinch) zoomAt((a.clientX + b.clientX) / 2 - r.left, (a.clientY + b.clientY) / 2 - r.top, d / pinch);
        pinch = d; return;
      }
      if (drag) { view.x = e.clientX - drag.x; view.y = e.clientY - drag.y; apply(); }
    });
    function up(e) { delete pts[e.pointerId]; drag = null; pinch = 0; p.classList.remove('dragging'); }
    p.addEventListener('pointerup', up); p.addEventListener('pointercancel', up);
  });
  window.addEventListener('resize', function () { if (img) fit(); });

  showOutputs();
})();
