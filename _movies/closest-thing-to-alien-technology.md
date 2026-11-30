---
layout: movie
title: "The Closest Thing We Have to Alien Technology"
director: "Veritasium (Derek Muller and Casper Mebius)"
studio: "Veritasium"
year: 2025
rating: "Not rated"
blurb: "How the machines that print the world's most advanced computer chips work: tin droplets, lasers, and the smoothest mirrors ever made."
grades: "7 to 11"
cs: 4   # 1 to 5, how much the film connects to computer science (hardware, not programming)
sel: 2   # 1 to 5, how much the film and worksheet touch CASEL (SEL) skills; author-judgment, see _standards/carriers/movies.json
no_csm: true   # a YouTube video, not a film: no Common Sense Media or Rotten Tomatoes entry
watch_page: true   # the full video is embedded on /movies/closest-thing-to-alien-technology-watch/ (no trailer here)
runtime: 55
video: MiUHjLxm3V0   # YouTube id; the player, parts and presets are drawn by _includes/movie-watch.html
parts:   # start in seconds, from the video's own chapter list
  - {start: 0, title: "The machine that saved Moore's Law"}
  - {start: 192, title: "How are microchips made?"}
  - {start: 551, title: "What is extreme ultraviolet lithography?"}
  - {start: 904, title: "Nuclear fusion to the rescue"}
  - {start: 1319, title: "How ASML conquered the chip world"}
  - {start: 2135, title: "Who are ASML's biggest customers?"}
  - {start: 2260, title: "The most important tech company in the world"}
  - {start: 2485, title: "Inside ASML"}
presets:   # "through" is the last part played; the video stops where the next part starts
  - {label: "Parts 1 to 5", through: 5}
  - {label: "Whole video, Parts 1 to 8", through: 8}
worksheets:   # data is a key in _data/movie_worksheets; through is the last part the sheet covers
  - {title: "Class period worksheet", through: 5, data: closest-thing-to-alien-technology-class, url: /movies/closest-thing-to-alien-technology-class-worksheet/}
  - {title: "Full video worksheet", through: 8, data: closest-thing-to-alien-technology, url: /movies/closest-thing-to-alien-technology-worksheet/}
---

## What happens

Veritasium, a popular science channel on YouTube, visits ASML, a Dutch company that makes the machines that print the most advanced computer chips. The video explains Moore's Law (the number of transistors on a chip doubling about every two years), how chips are made in layers, why engineers needed a new kind of light called extreme ultraviolet to keep making them smaller, and how a machine shoots tiny drops of tin with a laser tens of thousands of times a second to make that light. It also tells the story of how a Dutch company, a German optics maker and several other companies and governments worked together to build it.

## Why we watch it

This is the hardware side of computer science: where the chips that run every program actually come from. It is a good way to show students that computing depends on physics, engineering and teamwork across countries, and that a few companies are very hard to replace. It is a 55-minute YouTube video made by Veritasium, not a feature film. It is not rated; it has no violence or swearing, and the topic is physics and engineering. The worksheet has a computer science focus.
