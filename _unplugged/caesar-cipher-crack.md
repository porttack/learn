---
title: "Caesar Cipher: decoding with no key"
source: original
level: both
kind: [single, supplementary]
topics: [Codes and ciphers]
time: 20
grouping: "Solo, or pair up"
materials: "Pencil"
table_order: 2
generator: /unplugged/caesar-cipher-generator/
generator_presets:
  - { label: "Crack it (no key)", query: "mode=crack" }
---

If you have done the first [Caesar cipher activity]({{ '/unplugged/caesar-cipher/' | relative_url }}),
you can encode and decode when someone tells you the key. This sheet is
about the other situation: you intercept a message and nobody tells you
anything.

## Crack it: no key given

This time, nobody tells you the key. All you get is a scrambled message.

That sounds harder, but think about what a key actually is: just a whole
number from 1 to 25. There is no key 26, because shifting every letter by
26 places is the same as not shifting at all, and a key of 0 would not
hide anything. **That is only 25 possibilities in total.** You can simply
try every one of them until a real message falls out.

For example, suppose the message were **KHOOR**. Shift it back one key at
a time:

| Key | KHOOR shifted back |
|---|---|
| 1 | JGNNQ (nonsense) |
| 2 | IFMMP (nonsense) |
| 3 | **HELLO** (a real word!) |
{: .crack-example}

The key was 3. If it hadn't worked by 3, you would keep going: 4, 5, 6,
all the way to 25 if you had to.

<div class="keep-together" markdown="1">

**Now crack this message:**

<p class="cipher-crack-text"><code class="cipher-text">{{ site.data.unplugged.cipher_fixed.crack.cipher }}</code></p>

Use the grid below to keep track. For each key, shift the message back
that many places and jot down just enough of the result to tell whether it
is real words or nonsense. You can stop as soon as one works.

<table class="crack-grid">
{%- for row in (0..4) -%}
<tr>
{%- for col in (1..5) -%}
{%- assign k = row | times: 5 | plus: col -%}
<td><span class="crack-key">{{ k }}</span><span class="fill-line short"></span></td>
{%- endfor -%}
</tr>
{%- endfor -%}
</table>

</div>

<aside class="callout note" markdown="1">
**WHY THIS MATTERS**

You just checked every possible key by hand, and it probably only took a
few minutes. A computer can try all 25 in a fraction of a second, and it
does not even need to read the results: it can just check each attempt
against a list of real words and stop at the first match. A cipher with
only 25 possible keys has almost no protection against a machine, which is
exactly why real security today depends on keys with far more
possibilities than anyone, or anything, could ever try one by one.
</aside>

**[Learn more about the Caesar cipher](https://en.wikipedia.org/wiki/Caesar_cipher).**

**Next step:** for a faster way than trying every key, see [cracking it with letter frequency]({{ '/unplugged/caesar-cipher-frequency/' | relative_url }}). Or try a [Vigenère cipher]({{ '/unplugged/vigenere-cipher/' | relative_url }}),
which uses a whole keyword instead of one shift.

**Already comfortable with some Python?** [CS50's Caesar problem set]({{ '/cs50-psets/caesar/' | relative_url }})
has you code this exact cipher, with the key typed on the command line.

<section class="answer-key" markdown="1">
## Check your answers

**Crack it.** The key is **{{ site.data.unplugged.cipher_fixed.crack.key }}**. Shifting the
message back that many places gives:

> {{ site.data.unplugged.cipher_fixed.crack.plain | capitalize }}

If you found it with a different key than {{ site.data.unplugged.cipher_fixed.crack.key }}, check your
alphabet count. Only one key turns that message into real words.
</section>
