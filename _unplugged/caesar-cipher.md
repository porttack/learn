---
title: "Caesar Cipher: hiding a message"
lesson_plan: /unplugged/caesar-cipher-lesson-plan/
reviewed: 2026-10-03
slides: /unplugged/caesar-cipher-slides/
source: original
level: both
kind: [single, supplementary]
topics: [Codes and ciphers]
time: 25
grouping: "Solo, or pair up to trade coded messages"
materials: "Pencil"
table_order: 1
generator: /unplugged/caesar-cipher-generator/
generator_presets:
  - { label: "Key given", query: "mode=key" }
---

## Why hide a message?

Julius Caesar hid his orders by shifting every letter the same number of
places through the alphabet, so an enemy who intercepted one saw nonsense.
That is a **cipher**: a rule for scrambling a message and unscrambling it.

## How a shift works

Pick a number from 1 to 25: that is the **key**. To encode, slide every
letter that many places later in the alphabet, wrapping from Z back to A.

<table class="shift-example">
  <tr><th>Plain</th><td>H</td><td>E</td><td>L</td><td>L</td><td>O</td></tr>
  <tr><th>+3</th><td>K</td><td>H</td><td>O</td><td>O</td><td>R</td></tr>
</table>

With key 3, **HELLO** becomes **KHOOR**. Spaces stay spaces. To decode,
slide backward: KHOOR back 3 places is HELLO again.

## Your shift table

Write the alphabet twice: once in order, and once shifted. Fill in the
second row by counting forward your key's number of letters, wrapping from
Z back to A. Use pencil. No key yet? Use your birth month.

{% include unplugged/caesar-shift-table.html %}

## Decode these

Five messages, one key. Fill in your shift table for it first.

**Key: {{ site.data.unplugged.cipher_fixed.decode.key }}**

<ol class="cipher-messages">
{%- for m in site.data.unplugged.cipher_fixed.decode.messages -%}
<li><code class="cipher-text">{{ m.cipher }}</code><p class="fill-line"></p></li>
{%- endfor -%}
</ol>

## Encode one of your own

On scrap paper, pick your own key from 1 to 25 and write a short message
in capital letters, no punctuation. Use your shift table to encode it,
then copy just the encoded message onto the line below and swap papers
with a partner.

Message to swap: <span class="fill-line"></span>

Tell your partner the key and they can decode it, just backward. Nothing
in the answer key for this part: you are both right if you land back on a
real message. **Next:** [what if nobody tells you the key?]({{ '/unplugged/caesar-cipher-crack/' | relative_url }})

<p class="screen-only-note">Teachers: there is also an
<a href="{{ '/unplugged/caesar-cipher-wheel/' | relative_url }}">optional cut-out cipher wheel</a>
that does the same job as the shift table.</p>

<section class="answer-key" markdown="1">
## Check your answers

**Decode these (key {{ site.data.unplugged.cipher_fixed.decode.key }}).**

<ol class="cipher-messages">
{%- for m in site.data.unplugged.cipher_fixed.decode.messages -%}
<li>{{ m.plain | capitalize }}</li>
{%- endfor -%}
</ol>

</section>
