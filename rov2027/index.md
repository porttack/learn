---
layout: minimal
title: "ROV 2027: This Year's Competition"
permalink: /rov2027/
---

# ROV 2027: This Year's Competition

Lessons tied to the 2027 MATE ROV competition, **25 Years of Engineering for the Win: From the Deep Sea to Outer Space**. They are grouped by the competition's three tasks. A small <sup style="font-size:0.7em;color:#8a929c;font-weight:600;">R</sup> after a title means the lesson has a little extra for Ranger. Scouts can try it too. Printable sheets come with the lessons that need them.

Lessons that would still make sense next year are in [ROV: Our Core Lessons]({{ '/rov/' | relative_url }}). The manual itself, by topic, is the [RANGER 2027 Manual Navigator]({{ '/ranger2027/' | relative_url }}).

Tool for Task 2: the [Hurricane Map Tool]({{ '/rov2027/maptool/' | relative_url }}) checks the eye reading, plots the data sheet with wind speeds and the Saffir-Simpson key, writes the AI prompt, and saves a file for Google Earth. For practice, [Hurricane Path Practice]({{ '/rov2027/hurricane-practice/' | relative_url }}) makes a fresh set for a storm anywhere in the world: hurricanes, typhoons and cyclones.

{% assign lessons = site.rov2027 | where_exp: "l", "l.companion != true" | sort: "order" %}

<h2 id="task-1">Task 1: Zone Defense: Protecting the Pacific</h2>
{% assign group = lessons | where: "task", 1 %}
{% if group.size == 0 %}<p class="rov-sub">Nothing here yet.</p>{% endif %}
<ol class="rov-sessions">
{% for l in group %}
  <li><span class="rov-num" aria-hidden="true">{{ l.order }}</span><a href="{{ l.url | relative_url }}">{{ l.title }}</a>{% if l.slides %} <a class="lesson-companion-link" href="{{ l.slides | relative_url }}" aria-label="Slides: {{ l.title }}">&#9654; Slides</a>{% endif %}{% if l.classes contains 'ranger' %}<sup class="rsup" style="font-size:0.7em;color:#8a929c;font-weight:600;" title="A little extra for Ranger. Scouts can try it too.">R</sup>{% endif %}<br><span class="rov-sub">{{ l.subtitle }}</span></li>
{% endfor %}
</ol>

<h2 id="task-2">Task 2: Zero-G Training Camp: From Sea to Space</h2>
{% assign group = lessons | where: "task", 2 %}
{% if group.size == 0 %}<p class="rov-sub">Nothing here yet.</p>{% endif %}
<ol class="rov-sessions">
{% for l in group %}
  <li><span class="rov-num" aria-hidden="true">{{ l.order }}</span><a href="{{ l.url | relative_url }}">{{ l.title }}</a>{% if l.slides %} <a class="lesson-companion-link" href="{{ l.slides | relative_url }}" aria-label="Slides: {{ l.title }}">&#9654; Slides</a>{% endif %}{% if l.classes contains 'ranger' %}<sup class="rsup" style="font-size:0.7em;color:#8a929c;font-weight:600;" title="A little extra for Ranger. Scouts can try it too.">R</sup>{% endif %}<br><span class="rov-sub">{{ l.subtitle }}</span></li>
{% endfor %}
</ol>

<h2 id="task-3">Task 3: The Vertical Game: MATE Floats!</h2>
{% assign group = lessons | where: "task", 3 %}
{% if group.size == 0 %}<p class="rov-sub">Nothing here yet. The first float lesson, <a href="{{ '/rov/why-we-float/' | relative_url }}">Why we float</a>, is in the core lessons.</p>{% endif %}
<ol class="rov-sessions">
{% for l in group %}
  <li><span class="rov-num" aria-hidden="true">{{ l.order }}</span><a href="{{ l.url | relative_url }}">{{ l.title }}</a>{% if l.slides %} <a class="lesson-companion-link" href="{{ l.slides | relative_url }}" aria-label="Slides: {{ l.title }}">&#9654; Slides</a>{% endif %}{% if l.classes contains 'ranger' %}<sup class="rsup" style="font-size:0.7em;color:#8a929c;font-weight:600;" title="A little extra for Ranger. Scouts can try it too.">R</sup>{% endif %}<br><span class="rov-sub">{{ l.subtitle }}</span></li>
{% endfor %}
</ol>

<h2 id="after">After the tasks: the whole score, documents, build and safety</h2>
{% assign group = lessons | where: "task", 4 %}
{% if group.size == 0 %}<p class="rov-sub">Nothing here yet.</p>{% endif %}
<ol class="rov-sessions">
{% for l in group %}
  <li><span class="rov-num" aria-hidden="true">{{ l.order }}</span><a href="{{ l.url | relative_url }}">{{ l.title }}</a>{% if l.slides %} <a class="lesson-companion-link" href="{{ l.slides | relative_url }}" aria-label="Slides: {{ l.title }}">&#9654; Slides</a>{% endif %}{% if l.classes contains 'ranger' %}<sup class="rsup" style="font-size:0.7em;color:#8a929c;font-weight:600;" title="A little extra for Ranger. Scouts can try it too.">R</sup>{% endif %}<br><span class="rov-sub">{{ l.subtitle }}</span></li>
{% endfor %}
</ol>

