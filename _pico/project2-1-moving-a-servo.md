---
layout: lesson
title: "Project 2.1: Moving a Servo"
pathway: pico
order: 108
chapter: "p2.1"
standards_carrier: picoprojects
project: 2
project_part: 1
project_name: "Servo and Potentiometer"
label: "Project 2.1"
source: original
subtitle: "PWM for position instead of brightness, and a reusable servo.py"
---

This is for after `leds.py` from Project 1 is working, signed off, and no longer needed for today. A servo is a new breadboard, a new component, and the first time PWM means something other than brightness.

<aside class="callout warning" markdown="1">
**SERVOS AND POWER**

A servo pulls a lot more current than an LED, especially the instant it starts moving. [Chapter 3](/pico/03-physical-computing/#your-picos-pins) already warned about *brownouts*: too much current draw sagging your whole circuit's voltage, sometimes enough to reset your Pico. Keep fingers clear of the servo horn while it's moving, and unplug before you rewire anything.
</aside>

### Wire the servo

A servo has three wires, not two: signal, power, and ground. Check yours against its documentation if the colors differ from what's below, servo wire colors aren't fully standardized.

1. Ground wire to your **spare ground rail** from Project 1.1. You never needed it for the LED circuit; this is what it was wired and ready for.
2. Power wire to your **power rail**, the 3V3 rail from Project 1.1. A micro servo (like an SG90) runs fine on 3.3V, so there is no new power source to wire.

   Got a full-size servo instead? It will probably be unhappy on 3V3. Try **VBUS**, physical pin 40, instead. That is the Pico's own 5V, the same 5V your USB cable supplies. Even that may not be enough, since big servos usually want about 6V, so expect weak or jittery movement and don't be surprised if it still misbehaves.
3. Signal wire to GP16, physical pin 21.

### Set up PWM on the servo

```python
from machine import Pin, PWM

servo = PWM(Pin(16))
servo.freq(50)
```

Only 50 times a second, much slower than the LED's 1000. A servo doesn't care about flicker, it reads the *width* of each pulse, not how fast they repeat, and 50 Hz (a 20-millisecond period) is the standard RC servo rate.

### Duty cycle means angle now, not brightness

`duty_u16()` still sets a fraction of each cycle, the same function from Project 1.5, but a servo reads that timing completely differently: the width of the *on* pulse tells the motor what angle to turn to, not how bright to glow. Try these three in the REPL, one at a time, and watch the servo's position change instead of its brightness:

```python
servo.duty_u16(3277)
```

```python
servo.duty_u16(4915)
```

```python
servo.duty_u16(6554)
```

These are the low end, middle, and high end of the servo's range: a 1, 1.5, and 2 millisecond pulse out of the 20-millisecond cycle. How far that range actually turns depends on your servo. A standard servo sweeps about 180°, so these are 0°, 90°, and 180°. Many micro servos only cover about 90°, so for yours they are 0°, 45°, and 90°. Check which kind you have. Exact endpoints vary by model too, so don't worry if yours stalls or buzzes right at the extreme ends. Pull back toward center if it does.

### Turning any angle into a duty cycle

<aside class="callout challenge" markdown="1">
**CHALLENGE: setangle**

Save this as `servo.py`, with a function `setangle(servo, angle)` that moves a servo to any angle in its range (0 to 180, or 0 to 90 for a micro servo), not just the three you just tried by hand.

```python
from machine import Pin, PWM

def setangle(servo, angle):
    # TODO: turn angle into the right duty_u16 value, then set it
    pass
```

You already have three known points: the low end is 3277, the middle is 4915, the high end is 6554. Decide your servo's maximum angle (180 or 90) and use it as the top of your range. The angle you're given will usually fall between them, not land exactly on one. Figure out how to scale it: the same kind of range-to-range thinking as converting a number into binary in Project 1.4, just with these three reference numbers instead of place values.

Test it by adding these lines below your function, then saving and running the whole file:

```python
myservo = PWM(Pin(16))
myservo.freq(50)
setangle(myservo, 45)
```

Try a few different angles within your servo's range once that one works.
</aside>

<aside class="callout challenge" markdown="1">
**CHALLENGE: SWEEP**

Add a second function to the same `servo.py` file, `sweep(servo)`, moving the servo from its low end to its high end and back, over and over, forever, using `setangle` to actually move it. This is the same up-then-down loop shape as Project 1.5's `breathe1`, just driving an angle instead of a brightness.
</aside>

Once your servo sweeps back and forth on its own, you're done with it for a little while. [Project 2.2](/pico/project2-2-reading-a-potentiometer/) picks up the potentiometer on its own terms, and a joystick brings the servo back a few projects later.
