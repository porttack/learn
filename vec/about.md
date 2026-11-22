---
layout: minimal
title: "About Vectorize"
permalink: /vec/about/
---

<div class="lesson-crumbs">
  <a href="{{ '/vec/' | relative_url }}">&larr; Open the tool</a>
</div>

# Vectorize

Turns a picture (PNG, JPG, GIF, WebP or BMP) into an SVG drawing: outlines made of
lines and curves instead of pixels. Drop a picture in, change the settings, and watch
the vector version update next to the original. The counts show how many shapes,
holes and points the drawing has, so you can trade detail for a simpler file.

## For 3D work

* Use **Black shape on white**. Each dark area becomes one closed outline, holes included.
* Raise **Simplify** and **Ignore specks** until the shape stops changing but the point
  count drops. Fewer points make a cleaner extrusion and a faster render.
* Set the **width in millimeters** before you download. The SVG then imports at that size.
* In OpenSCAD: `linear_extrude(height = 3) import("picture.svg", center = true);`
  (or drop the file onto the [3D Files](/stl/) page, which can extrude an SVG).
* Gray levels and Color make one shape per color. A 3D program usually flattens these
  into one outline, so for printing you often want separate runs of Black shape instead
  (one with a low cutoff, one with a high cutoff).

## Privacy

The picture is read and traced inside your browser tab. Nothing is uploaded, no cookies
are set and nothing is stored. The page's security policy blocks it from contacting
other sites.

## Credit

Tracing is done by [imagetracer.js](https://github.com/jankovicsandras/imagetracerjs)
1.2.6 by András Jankovics, released into the public domain under the Unlicense. The
unmodified copy is `/vec/imagetracer.js`.
