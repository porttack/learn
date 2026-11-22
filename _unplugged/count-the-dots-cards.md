---
title: "Count the Dots: dot cards to cut out"
source: cs-unplugged-2015
source_url: "https://classic.csunplugged.org/activities/binary-numbers/"
original_print: "https://classic.csunplugged.org/documents/activities/binary-numbers/unplugged-01-binary_numbers.pdf"
level: both
companion: true
name_line: false
---

<p class="screen-only-note">One student set per page 1, for the <a href="{{ '/unplugged/count-the-dots-lesson-plan/' | relative_url }}">Count the Dots lesson plan</a> (the <a href="{{ '/unplugged/count-the-dots/' | relative_url }}">worksheet</a> works without them). Print a page 1 for each student and let them cut their own: no card stock or teacher prep needed. Pages 2 to 6 are demonstration cards for you, one per page.</p>

Cut out your five cards along the dashed lines. Lay them in a row from
16 down to 1, left to right.

<div class="dot-cards-page">
  <img src="{{ '/assets/img/unplugged/count-the-dots/cards-to-cut.svg' | relative_url }}" alt="Five dot cards to cut out, with 1, 2, 4, 8, and 16 dots. Cut along the dashed lines.">
</div>

<p class="screen-only-note">For the teacher: the pages below are big demonstration cards, one per page, for five students to hold at the front of the room. Print these once.</p>

{% assign demo = "16,8,4,2,1" | split: "," %}
{% for n in demo %}
<div class="dot-cards-demo">
  <img src="{{ '/assets/img/unplugged/count-the-dots/demo-card-' | append: n | append: '.svg' | relative_url }}" alt="Big demonstration card with {{ n }} dot{% if n != '1' %}s{% endif %}">
</div>
{% endfor %}
