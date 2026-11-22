---
title: "Binary Battleship: lesson plan"
source: original
level: both
companion: true
name_line: false
---

A teacher-led launch for [Binary Battleship]({{ '/unplugged/binary-battleship/' | relative_url }}):
pairs play Battleship, but call every shot as a binary row and column
label. About **35 minutes**, including the paired game itself.

## Students will be able to

- Convert a binary row or column label to decimal, and back, in the
  middle of live play (not just on paper, under time pressure).
- Explain why a grid's size decides how many bits a label needs.
- Play a full round of Battleship with a partner using binary coordinates.

## Before class

- This lesson assumes [Count the Dots]({{ '/unplugged/count-the-dots/' | relative_url }})
  already happened: it's where "place value doubles each digit" gets
  taught. If your class hasn't done it yet, do that first, or spend extra
  time on the demonstration below.
- Print one page per **pair**, choosing which half of the page each
  partner sees with the **Show** links at the top: `?player=A` for one
  partner, `?player=B` for the other. Every pair printed from the same
  page gets the same two fleets, so if you'd rather every pair hunt
  different ships, pull fresh fleets from the
  [New set page]({{ '/unplugged/binary-battleship-generator/' | relative_url }})
  instead, printing each set's A and B pages the same way.
- Have students sit across from a partner, not side by side: it's much
  harder to accidentally see a grid you're not supposed to.
- Print [How to Play]({{ '/unplugged/binary-battleship-how-to-play/' | relative_url }})
  once for yourself: boards from the New set page don't repeat the rules
  on every sheet, so keep this at your desk for a mid-game reminder.

## The lesson

### 1. Hook (5 minutes)

Ask: *"How would you label the rows and columns of a grid if the only
digits you had were 0 and 1?"* Take a guess or two, then: *"That's
exactly what you're about to do, calling shots in Battleship."*

### 2. Demonstration (5 minutes)

Draw a small grid on the board, rows and columns numbered in binary
(3-bit labels, 0 through 7). Pick a square and have the class read its
label as a binary number, then convert it to decimal together, the same
way the sheet shows: add up the place value under every `1` digit.

Call out a decimal row and column ("row 5, column 3") and ask the class
to give you the binary labels back. Do this a few times until it feels
quick, not just correct.

### 3. Pair up and set the rules (5 minutes)

Hand out the pages, one half to each partner, face down until both are
seated. Walk through **How to Play** on the sheet together:

- Call a shot by naming the row label, then the column label.
- Say the decimal value too: *"Row 101, that's 5, column 011, that's
  3."* Your partner checks that the decimal is right before answering.
  This is the rule worth emphasizing: it's what turns every single shot
  into a binary-to-decimal check, instead of leaving the conversion for
  the questions at the end.
- Mark every result on your own "My shots" grid: an X for a hit, a dot
  for a miss. First to sink every square of the other fleet wins.

### 4. Play (20 minutes)

Pairs play. Walk the room and listen for shots called without the
decimal check: that's the moment worth stopping at, since it's the one
habit that makes the whole game a running binary drill instead of a
guessing game with extra steps.

**Finished early?** Rather than tracking winners across the room, hand
fast pairs a harder rematch instead: the
[16 by 16 board]({{ '/unplugged/binary-battleship-16/' | relative_url }})
(4-bit labels) or the hex level from the
[New set page]({{ '/unplugged/binary-battleship-generator/' | relative_url }}).
Games finish at very different times pair to pair, so a class-wide
playoff mostly means fast pairs waiting on slow ones; a bigger grid gives
them a real next challenge without needing a bracket or a shared clock.

### 5. Wrap-up (5 minutes)

Have pairs answer the **After the Game** questions on the sheet before
you collect it. Ask one pair to share their answer to "why does a 3-digit
label give you exactly 8 possible rows" out loud: it's the question that
generalizes to the 16 by 16 board and to bits in general.

## Going further

- **Previous lesson:** [Count the Dots]({{ '/unplugged/count-the-dots/' | relative_url }})
  teaches the place-value idea this game assumes.
- **Next lesson:** [Pixel Pictures]({{ '/unplugged/pixel-pictures/' | relative_url }})
  uses the same binary digits to store a picture instead of a grid
  coordinate.
- **Harder grid, same rules:** [Binary Battleship: 16 by 16]({{ '/unplugged/binary-battleship-16/' | relative_url }}).
