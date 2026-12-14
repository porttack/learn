---
layout: default
title: Privacy Policy
permalink: /privacy/
---
<!--
DRAFT NOTES, delete before publishing
- Updated by Claude, 2026-12-13, after an audit of what the site loads and stores. Everything I added is marked here; the rest is your published text, unchanged.
- Added: the "Short version" list of exceptions (it said there were two, and there are more); the "What is not on this site" corrections (forms/uploads and embedded content); the sections "3D tools: OpenSCAD, 3D Files and Python in 3D", "Slide decks and code libraries" and "Videos and other embedded content".
- What I found: slide decks load React and Babel from unpkg.com (20 pages); the 3D tools load libraries from cdn.jsdelivr.net, can read from GitHub and, if you sign in with your own token, save to it or publish a public gist; the token and your work are kept in the browser; YouTube players on movie and CS50 pages; one image from cs50.harvard.edu and one terminal recording from asciinema.org. The Google Drive option in 3D Files is switched off (no client ID set).
- Not changed, but for you to decide: the FERPA and children's sections are legal claims written before these tools were added. A student can publish a public gist from the OpenSCAD page with their own GitHub account; the FERPA section does not mention it.
- Not checked: how GitHub, unpkg.com, jsDelivr or YouTube log requests; whether the CS50 problem pages' embeds set cookies (the youtube-nocookie.com player is used on some pages, the plain youtube.com player on others).
-->

# Privacy Policy

Effective date: November 4, 2026. Updated December 13, 2026.

## Short version

This site does not collect, store, or transmit any personal information
from anyone who visits it. There are no accounts, no forms, and no
analytics or tracking scripts. Almost every page is a static file with
nowhere for visitor data to go, even if that were the intent.

A few pages are exceptions, and each is explained in full below.
Several tools keep your own work in your own browser's local storage:
the Working in Python pathway (JupyterLite), TurtleLab, and the 3D tools
(OpenSCAD, 3D Files and Python in 3D). That storage stays on your device and is
never sent to a server run by this site. The 3D tools can also, only when you
press a button, read from or save to GitHub, and for saving they use a GitHub
token you paste in yourself. Slide decks load a few code libraries from another
site (unpkg.com), the 3D tools load libraries from jsDelivr, and some pages show a YouTube video player or a picture or recording
from another site. (JSLogo, a Logo interpreter we host, keeps nothing at all.)

## Why that is true, technically

This site is built with [Jekyll](https://jekyllrb.com/) and published
through [GitHub Pages](https://pages.github.com/). At publish time,
every page is compiled once into a plain HTML file. Those files are
pushed to GitHub, and GitHub Pages serves those exact, unchanging files
to every visitor's browser.

That means:

- **There is no server-side application.** No code runs per visitor,
  per request, or at all, on any server under anyone's control. Where a
  page needs to run code, such as the in-browser Python notebooks
  described below, that execution happens entirely inside the visitor's
  own browser, not on a server.
- **There is no database.** A database exists to give an application
  somewhere to write data. There is no application here, so there is
  nothing to write to and nothing that persists between visits.
- **There are no forms or submission handlers.** Nothing on this site
  asks a visitor to type in a name, email address, or any other
  information, because there is no code path that could do anything
  with it if they did.
- **The entire site is public source.** Every file that produces every
  page is visible in the public repository at
  [github.com/porttack/learn](https://github.com/porttack/learn). There
  is no hidden logic. Anyone can verify this policy by reading the
  source directly, or by viewing a page's source in their browser.

In short, this is not a case of "we promise not to look at the data."
There is no mechanism by which data could be collected in the first
place.

## What is not on this site

- No user accounts or login of any kind
- No analytics (for example, Google Analytics), tracking pixels, or
  advertising code
- No comment sections or embedded widgets that require a login. The only third-party content on pages is described below (code libraries, video players and a few pictures).
- No forms or quizzes. The only things that can send something to another service are the GitHub buttons in the 3D tools, and only when you press them (see below).
- No cookies of any kind used to identify, track, or recognize you
  across visits or across sites. (The Working in Python pathway and
  TurtleLab keep your work locally using your browser's storage, not
  cookies; both are explained below.)

## Interactive Python notebooks (JupyterLite)

The Working in Python pathway embeds
[JupyterLite](https://jupyterlite.readthedocs.io/), a full Python
environment that runs entirely inside your browser tab using
WebAssembly (specifically, Pyodide, a WebAssembly build of Python).
There is no server-side Python kernel anywhere. When you run a cell,
the computation happens on your own device, the same way a browser game
runs entirely on your device.

To let you keep your work between visits, without a server to save it
to, JupyterLite stores your notebook files and workspace settings using
your browser's own local storage: mainly `IndexedDB` (for the notebook
files themselves) and `localStorage` (for interface state, like which
files you have open). This is ordinary behavior for any browser
application that needs to remember state without a server, the same way
a browser game might save your progress locally. It means:

- Your saved notebooks and edits live only in your browser, on your
  device.
- That storage is scoped to this site's address, the same as any other
  website's local storage. Other sites cannot read it.
- Nothing in it is transmitted to, or retrievable by, this site, the
  course teacher, or GitHub. There is no server-side code here that
  could receive it, per the architecture described above.
- You can clear it at any time through your browser's site settings.
  Doing so resets your saved notebooks in that environment.

No cookie is involved in saving your work. (JupyterLite's underlying
code is adapted from full Jupyter Server, which separately checks for a
`_xsrf` cookie as cross-site request forgery protection when talking to
a real server over the network. Because there is no real server here,
that check is inert: it has nothing to read and nothing meaningful to
set. It plays no role in storing your notebooks and carries no
information about you.)

## TurtleLab

[TurtleLab]({{ '/turtlelab/' | relative_url }}) is a block-based drawing tool
that, like the rest of this site, is a folder of static files. It runs
entirely in your browser tab. It makes no network requests while you use it
and sets no cookies.

So that refreshing the page does not lose your blocks, TurtleLab keeps one
copy of your current blocks, and the words on any sticky notes or write blocks you typed, in
your browser's local storage, as a single item
named `turtlelab-project`. It is plain text, it stays on your own device, and
it is never transmitted anywhere. It is removed when you press New or clear
this site's data in your browser's settings. Because it lives in the browser,
anyone who uses the same browser profile on that device can see it, so on a
shared computer press New when you are finished. The Save button downloads a
picture to your own device, and only when you press it.

TurtleLab's own [privacy page]({{ '/turtlelab/privacy.html' | relative_url }})
lists the details for IT staff and explains how to check each claim in your
browser's developer tools.

## JSLogo

[JSLogo]({{ '/logo/' | relative_url }}) is a real Logo interpreter that runs in your
browser. It is open source software by Joshua Bell, and we keep a copy on this site
instead of sending you to the original, so that what you type never goes to another
website. The copy makes no request to any other site (it is built so the browser would
refuse one), sets no cookies, and keeps nothing in your browser: the original saved your
procedures and history on your device, and that has been removed, so a refresh starts
fresh. TurtleLab's Logo box has a button that opens your program in JSLogo. The program
travels in the part of the address after the `#`, which stays in your browser, and it is
opened on this same site. What changed from the original is listed on the
[about page]({{ '/logo/about-this-copy.html' | relative_url }}).

## 3D tools: OpenSCAD, 3D Files and Python in 3D

The [OpenSCAD](/openscad/) page, the [3D Files](/stl/) page and the Python in 3D
lessons run in your browser. They load their code libraries (three.js and
similar) from [cdn.jsdelivr.net](https://www.jsdelivr.com/), a public code host,
so jsDelivr can see your IP address, browser type and which page asked, as with
any request. Your designs, and the Python you type, are not sent to this site.

To let you keep your work between visits, they use your browser's local storage:
the code or drawing you are working on, the files you opened, and a note that
hands a project from one page to another. It stays on your device and is not a
cookie. You can clear it through your browser's site settings.

Both pages can also talk to GitHub, but only for things you ask for. If you paste
a link to a `.scad` file, a gist or a repository, the page fetches it from
GitHub (`api.github.com`, `raw.githubusercontent.com`), so GitHub sees the
request. If you want to save a file to a repository, or use "Share as public
gist", you paste a GitHub personal access token yourself. The page keeps that
token in your browser's local storage, under a name that includes the repository,
and sends it only to GitHub. Anyone who uses the same browser profile on that
device could use it, so on a shared computer remove it when you are finished.
**Anything you publish to GitHub this way is stored by GitHub under your own
account, may be public, and is governed by GitHub's policies, not this one.**
3D Files also has a Google Drive option; it is switched off, and nothing is sent
to Google unless that is ever turned on, in which case this page will be updated
first. The [Vectorize](/vec/) page keeps everything in your browser: its page policy
tells the browser to refuse any request to another site.

## Slide decks and code libraries

The slide decks (the pages marked "slides") use React and Babel, two open source
code libraries, which they load from [unpkg.com](https://unpkg.com), another
public code host, instead of from this site. When a slide deck opens, your browser
asks unpkg.com for those files, so unpkg.com and the network that serves it can
see your IP address, browser type and which page asked. Nothing you do on the
slides is sent anywhere.

## Videos and other embedded content

The movie pages show the film's trailer, and some CS50 problem pages show a
walkthrough video, in a YouTube player. YouTube is run by Google. Most pages use
the "privacy-enhanced" player (`youtube-nocookie.com`), which YouTube says does
not store information about you until you play the video; a few use the regular
`youtube.com` player. When a page with a player loads, your browser contacts
YouTube, and if you play the video YouTube's own privacy policy applies. One CS50
problem page also loads a picture from cs50.harvard.edu and a terminal recording
from [asciinema.org](https://asciinema.org). Those sites see the request, as above.

## Hosting and standard web server logs

This site is hosted by GitHub, Inc. through GitHub Pages. Like any web
host, GitHub's own infrastructure necessarily processes basic connection
information (such as IP address, browser type, and requested page) to
deliver files to a visitor's browser. That is standard web server
operation performed by GitHub as the hosting provider. It is not
something collected, stored, or accessible to whoever maintains this
site's content. GitHub's handling of that information is described in
[GitHub's own Privacy Statement](https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement),
which governs GitHub's infrastructure, not this site's content or this
policy.

## Why this means there are no FERPA education records here

The Family Educational Rights and Privacy Act (FERPA, 34 CFR Part 99)
governs "education records": records directly related to a student that
are maintained by an educational agency or a party acting for one. This
site maintains no such records, because:

- It collects no student-identifiable information, as described above.
- It stores no grades, assignments, submissions, or student work
  product on any server. (Work a student does in the browser, such as
  notebooks or TurtleLab blocks, can be kept in that student's own
  browser storage, as described above.) Anything shown on this site
  (including course templates, such as example engineering-team
  documents in the robotics pathway) is instructional material, not a
  record about any individual student.
- It has no database, account system, or backend that could persist
  any visitor's data, student or otherwise. This includes the
  in-browser Python notebooks and TurtleLab's automatic copy of your
  blocks, both described above: work saved there is written only to the
  student's own browser storage, never to a server,
  so it is not a record maintained by anyone but the student's own
  device.

Because no personally identifiable student information is collected,
stored, or transmitted through this site, its use does not implicate
FERPA's disclosure or consent requirements.

## Links to other sites

Some pages link to outside resources: competition manuals, Creative
Commons license text, reference documentation, and the companion
[python.porttack.com](https://python.porttack.com) site. Those sites
have their own privacy practices, which this policy does not cover.

## Children's privacy

Because this site collects no personal information from any visitor, it
does not knowingly collect personal information from children under 13.
There is no consent mechanism because there is nothing to consent to.

## Changes to this policy

If this site ever adds something that changes what is described above
(a form, a comment system, analytics, or similar), this page will be
updated first, with a new effective date, before that feature goes live.
The full history of this page is also public in the
[site's repository](https://github.com/porttack/learn/commits/main/privacy.md).

## Questions

Questions about this policy can be filed as an issue on the
[public repository for this site](https://github.com/porttack/learn/issues).
