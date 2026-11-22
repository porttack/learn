---
title: "Binary Battleship: how to play"
source: original
level: both
companion: true
name_line: false
---

The rules for [Binary Battleship]({{ '/unplugged/binary-battleship/' | relative_url }}),
plus a worked example for reading a label at every grid size this game
comes in. Print this once and keep it at your desk: boards from the
[New set page]({{ '/unplugged/binary-battleship-generator/' | relative_url }})
don't repeat the rules on every sheet, so this is what to point a student
to for a reminder mid-game.

{% include unplugged/battleship-rules.html %}

## Reading a label

Binary and hex labels both work the same way: add up the value standing
under every digit that's "on" to get the row or column number.

### 8 by 8 board: 3-bit labels

Each place is worth double the one to its right: 4, 2, 1.

<table class="place-value-demo">
  <tr><th>Place value</th><td>4</td><td>2</td><td>1</td></tr>
  <tr><th>Digit</th><td>1</td><td>0</td><td>1</td></tr>
</table>

`101` = 4 + 0 + 1 = **5**.

### 16 by 16 board: 4-bit labels

One more place on the left, still double the place before it: 8, 4, 2, 1.

<table class="place-value-demo">
  <tr><th>Place value</th><td>8</td><td>4</td><td>2</td><td>1</td></tr>
  <tr><th>Digit</th><td>1</td><td>0</td><td>1</td><td>0</td></tr>
</table>

`1010` = 8 + 0 + 2 + 0 = **10**.

### Hex challenge: one digit, no adding

A single hex digit stands for the row or column number directly, 0
through 15, with A through F standing in for 10 through 15.

<table class="battleship-ref">
  <tr><th>Hex</th><td>0</td><td>1</td><td>2</td><td>3</td><td>4</td><td>5</td><td>6</td><td>7</td><td>8</td><td>9</td><td>A</td><td>B</td><td>C</td><td>D</td><td>E</td><td>F</td></tr>
  <tr><th>Decimal</th><td>0</td><td>1</td><td>2</td><td>3</td><td>4</td><td>5</td><td>6</td><td>7</td><td>8</td><td>9</td><td>10</td><td>11</td><td>12</td><td>13</td><td>14</td><td>15</td></tr>
</table>
