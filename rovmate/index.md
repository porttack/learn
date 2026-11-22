---
layout: minimal
title: "ROV Scout Journey"
permalink: /rovmate/
---

# ROV Scout Journey

Eleven sessions of about four hours for a first MATE ROV team. Students build an AngelFish ROV from [SeaMATE's kit and teaching materials](https://seamate.org/collections/angelfish-rovs), test it in the pool, then add a float, props, real company roles and a final presentation.

These pages are the teacher's plan: what to prepare, a clock for each session, which slide decks and documents to use, and what students should leave with. SeaMATE's materials are rich for the build (sessions 1 to 4) and thin after that, so sessions 5 to 11 begin as short outlines for you to fill in.

{% assign sessions = site.rovmate | sort: "order" %}
{% for phase in site.data.rovmate_phases %}
<section class="rov-phase" style="--c: hsl({{ phase.hue }}, 55%, 42%); --cb: hsla({{ phase.hue }}, 55%, 50%, .09)">
  <h3>{{ phase.title }}</h3>
  <p>{{ phase.blurb }}</p>
  <ol class="rov-sessions">
{% for s in sessions %}{% if s.phase == phase.id %}
    <li><span class="rov-num" aria-hidden="true">{{ s.order }}</span><a href="{{ s.url | relative_url }}"><span class="visually-hidden">Session {{ s.order }}: </span>{{ s.title }}</a>{% if s.stub %} <span class="rov-meta">outline</span>{% endif %}<br><span class="rov-sub">{{ s.subtitle }}</span></li>
{% endif %}{% endfor %}
  </ol>
</section>
{% endfor %}

## For the teacher

- [What to order]({{ '/rovmate/materials/' | relative_url }}): the kit, tools and pool equipment, with links to where SeaMATE sells them.
- [The library]({{ '/rovmate/library/' | relative_url }}): every slide deck, document and PDF in SeaMATE's AngelFish General Guide, with the number of slides in each deck and the part of the guide it belongs to.
- [The MATE map]({{ '/standards/mate/' | relative_url }}): how the skills and competencies in these sessions connect to the standards and to what MATE says it builds.

## About the slides

The decks are SeaMATE's AngelFish teaching materials, shared by MATE under a CC BY-NC-SA 4.0 licence. Each session links to the original slides on Google, where the instructor narration plays, and to a page here with the text of the slides, which can be searched and printed. The decks are credited to MATE on those pages. The sessions themselves are original.
