---
layout: minimal
title: "Watch: The Closest Thing We Have to Alien Technology"
permalink: /movies/closest-thing-to-alien-technology-watch/
---

{% assign film = site.movies | where: "slug", "closest-thing-to-alien-technology" | first %}
<p class="pathway-back"><a href="{{ film.url | relative_url }}">&larr; Back to the movie page</a></p>

# The Closest Thing We Have to Alien Technology

{% include movie-watch.html film=film %}

The full video, 55 minutes, by [Veritasium](https://www.youtube.com/@veritasium). It plays from YouTube. The video includes a short sponsor message from its creator.

<p>{% for w in film.worksheets %}{% assign idx = w.through %}{% if idx >= film.parts.size %}{% assign end = film.runtime | times: 60 %}{% else %}{% assign end = film.parts[idx].start %}{% endif %}<a class="print-button" href="{{ w.url | relative_url }}">{{ w.title }} (Parts 1 to {{ w.through }}, {% if idx >= film.parts.size %}{{ film.runtime }}{% else %}about {{ end | divided_by: 60.0 | round }}{% endif %} min)</a> {% endfor %}</p>
