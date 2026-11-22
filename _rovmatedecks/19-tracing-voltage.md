---
layout: lesson
title: "Tracing Voltage through the AngelFish ROV"
pathway: rovmatedecks
label: "AngelFish slides, text outline"
order: 19
source: mate-angelfish
source_url: "https://docs.google.com/presentation/d/e/2PACX-1vSh6ZvZqiBwSFxakRX8xcAEMhnHJlqfrmDLYztcvP94ZT4adHUYwgkqycv0LsUaVdbqfLYQSk_DmmxJ/pub?start=false&loop=false&delayms=3000"
link_label: "original slides"
deck_id: tracing-voltage
slide_count: 34
section: troubleshooting
standards_open: true
permalink: /rovmate/decks/tracing-voltage/
---
<p class="rov-back"><a href="/rovmate/library/">&larr; ROV library</a></p>

The slide text of <strong>Tracing Voltage through the AngelFish ROV</strong>, from the <em>Troubleshooting</em> part of SeaMATE's AngelFish General Guide: 34 slides. Pictures, diagrams and the instructor's narration are in the [original slides on Google](https://docs.google.com/presentation/d/e/2PACX-1vSh6ZvZqiBwSFxakRX8xcAEMhnHJlqfrmDLYztcvP94ZT4adHUYwgkqycv0LsUaVdbqfLYQSk_DmmxJ/pub?start=false&loop=false&delayms=3000); this page is the text, so it can be searched and printed. Slide text is MATE's, shared under CC BY-NC-SA 4.0.

### Slide 1

- How to Test for a Broken Circuit
- Using a multimeter to find a broken circuit or fault in your system.

### Slide 2

- (pictures only)

### Slide 3

- Part 1: A simple circuit
- We will use the simple circuit kit to create a simple, series circuit. We will then use our multimeter to test voltage at various points in the circuit. 6V power → SPST switch → 1000 ohm resistor → LED
- Red, Black, Brown, Gold

### Slide 4

- A simple circuit: TEST POINTS
- We will be testing voltage at each of the following points.

### Slide 5

- A simple circuit: Testing for 6 volts
- Turn your multimeter dial to Volts DC. Clip the black lead of the multi-meter into Test point H. It will stay here for the duration. (The stripped end of the black wire coming from the batteries and the black lead should be touching each other and secure in the black alligator clip). Turn the SPST switch to on. The LED should shine. Test the voltage of the battery pack. Touch the red lead of the multimeter to point A. You should read approximately 6 volts (hereafter just called 6V). Move the red lead to point B. You should still read 6 volts.

### Slide 6

- A simple circuit: Testing for 6 volts
- Move the red lead to point C. You should still read 6 volts. Move the red lead to point D. You should still read 6 volts. Move the red lead to point E. Now you should read something less than 6 volts, somewhere around 2 or 3 volts (this can vary). This is proper operation. The resistor uses / eats up some of the voltage, so you should read less voltage. Move the red lead to point F. The wire does not use / eat voltage, so you should still read approximately 2.5 volts.

### Slide 7

- A simple circuit: Testing for 6 volts
- Move the red lead to point G. You should now read 0 volts. Most likely your meter will not read exactly 0, but will bounce around in the millivolt range (there should be a small m before the reading). We are calling this low reading 0 volts from here on out. The LED uses / eats voltage too, so you expect a drop. Since the LED and resistor are the only loads in the circuit, the voltage reading should be 0 volts. The circuit uses all the voltage provided, divided up between the various loads. Keep your black lead clipped into the black battery lead. Turn your SPST switch OFF. Your LED should turn off.

### Slide 8

- A simple circuit: Testing for 6 volts
- Move the red lead to point A. You should read 6 volts. Move the red lead to all the other test points and measure the voltage. You should measure 6 volts at point A and B. You should measure 0 volts at all other test points. The switch in the off position is a break / open circuit. Everything on the “upstream” side (the side connected to red / battery positive) will read the full voltage. Everything “downstream” of the break (the side of the break connected to the black / battery ground) will read 0 volts.

### Slide 9

- A simple circuit: TEST POINTS
- Break the circuit at the “upstream” side of the LED, point F. Detach the yellow alligator clip from the LED. Do not let them touch. Turn the SPST switch on. The LED should not shine.

### Slide 10

- A simple circuit: Testing for 6 volts
- Move the red lead to point A. You should read 6 volts. Move the red lead to point B. You should still read 6 volts. Move the red lead to point C. Provided the switch is on, you should read 6 volts. Move the red lead to point D. You should still read 6 volts. Move the red lead to point E. You should read 6 volts. With a break in the system, electricity is not running, and the resistor does not use / eat any voltage. So you will read 6 volts “downstream” of the resistor in an open circuit.

### Slide 11

- A simple circuit: Testing for 6 volts
- Measure voltage on the detached end of the yellow alligator clip. You should read 6 volts at the end of the yellow alligator clip. Move the red lead to the LED leg where the yellow alligator clip would have been attached. You should read 0 volts. You have just identified the fault point. When a series circuit is not working, you will read full voltage everyone “upstream” of the break, 0 volts everyone downstream of the break. Where the voltage reading changes from 6 volts to 0 volts is your problem area.

### Slide 12

- A simple circuit: Testing for 6 volts
- Put your circuit back together (re-attach the yellow alligator clip to the LED leg). Break the circuit somewhere else - your choice. Using your knowledge you have gained so far, what should the voltage be at each test point? Go ahead and measure the voltage at each point to verify your guesses. This is how we trace voltage through a circuit while troubleshooting. Know what the voltage should be, then measure it with a meter. When the voltage drops to 0, you have located your problem / fault area.

### Slide 13

- A simple circuit: VIDEO
- Video: The process of testing voltage in a simple circuit.

### Slide 14

- Part 2: A simple DPDT circuit
- We will use the simple circuit kit to create a simple circuit using the Double Pole, Double Throw (DPDT) knife switch.

### Slide 15

- DPDT circuit: TEST POINTS
- We will be testing voltage at each of the following points.

### Slide 16

- A DPDT circuit: Testing for 6 volts
- Turn your multimeter dial to Volts DC. Clip the black lead of the multi-meter into Test point H. It will stay here for the duration. (The stripped end of the black wire coming from the batteries and the black lead should be touching each other and secure in the black alligator clip). Leave the knife switch up, in the off position. The motor should not turn. Test the voltage of the battery pack. Touch the red lead of the multimeter to point A. You should read approximately 6 volts (hereafter just called 6V).

### Slide 17

- A DPDT circuit: Testing for 6 volts
- Push the knife switch to the side the green and yellow alligator clips are attached to. The motor should turn. Test the voltage at point A again. You are probably going to read approximately 5.5 volts, or just under 6 volts. Under a load (the motor turning), voltage tends to drop over the entire system. We are going to still call this reduced voltage 6 volts. Move the red lead to point B. You should still read 6 volts. Move the red lead to point C. You should still read 6 volts.

### Slide 18

- A DPDT circuit: Testing for 6 volts
- Move the red lead to point D. You should still read 6 volts. Move the red lead to point E. At this point, voltage should drop to 0 volts (or bounce around in the millivolts). Points F, G and H should also read 0 volts. Since there is only one load on this circuit, the motor uses / eats all the voltage. Everything “upstream” will read 6 volts, everything downstream will read 0 volts.

### Slide 19

- A DPDT circuit: Testing for 6 volts
- Throw the DPDT switch in the other direction (connecting to the posts on the opposite side of where the green and yellow alligator clips are). Measure the voltage at each test point. Now the yellow alligator clip is “upstream” of the motor, so points A, B, F and E should read 6 volts. The green alligator clip is “downstream” of the motor, so points C, D, G, and H should read 0 volts.

### Slide 20

- DPDT circuit: TEST POINTS
- Break the circuit at point C. Detach the green alligator clip from the DPDT switch. Do not let them touch. Turn the DPDT switch on. The motor should not turn.

### Slide 21

- A DPDT circuit: Testing for 6 volts
- Push the knife switch to the side the green and yellow alligator clips are attached to. With a break in the circuit, the motor should not turn. Test the voltage at point A. You should read 6 volts. Move the red lead to point B. You should still read 6 volts. Move the red lead to the post that the green alligator clip was attached to (but is not anymore). You should read 6 volts. Move the red lead to the open end of the green alligator clip. You should read 0 volts. This is the problem / fault area.

### Slide 22

- A DPDT circuit: Testing for 6 volts
- Test the voltage at points D, E, F, G and H. You should read 0 volts at all points. Throw the DPDT switch in the other direction (connecting to the posts on the opposite side of where the green and yellow alligator clips are). The green clip should still be detached. Measure the voltage at each test point. Now the yellow alligator clip is “upstream” of the break in the circuit, so points A, B, F, E and D should read 6 volts. Points C, G, and H are “downstream” of the break, so should read 0 volts.

### Slide 23

- A DPDT circuit: Testing for 6 volts
- Re-clip the green alligator clip to point C. Unclip the black alligator clip from point G. Test the voltage at all points. You should read 6 volts at all points until you come to the fault. So points A, B, C, D, E, and F should read 6 volts. The post where the black alligator clip should be attached should read 6 volts. The open, un-clipped end of the black alligator clip should read 0 volts.

### Slide 24

- Testing for a Broken Circuit
- This is the process for using a multimeter to test for a broken circuit. A visual inspection is the first step, and with the simple circuit kit the break is visually easy to see. But when the break is in the soldering or components mounted to a circuit board, a visual inspection may not be enough. When the problem cannot be seen visually, the multi-meter can find the area of issue.

### Slide 25

- Testing a DPDT Switch (AngelFish)
- Using a multimeter to determine whether a switch is bad or corroded.

### Slide 26

- Testing a Switch
- Turn your multimeter to Resistance (Ohms setting).
- A DPDT switch is included in the simple circuits kit. If you have not assembled your AngelFish, there will be switches in the kit as well. Look closely at the back, each of the six posts are numbered.

### Slide 27

- Testing a Switch
- Attach the red lead from your multimeter to Post #2 on the back of the switch. Attach the black lead from the multimeter to Post #1 on the back of your switch (you may want to use an alligator clip to secure the lead to the post). Push the switch away from Post #1, towards post #3 and Post #6. Your multimeter should read 0.0 ohms (this may climb to 0.4 ohms - that is okay). Move the black lead from Post #1 to Post #3. Push the switch away from Post #3, towards Post #1 and Post #4. Your multimeter should read 0.0 ohms.

### Slide 28

- Testing a Switch
- Move the red lead from your multimeter to Post #5 on the back of the switch. Attach the black lead from the multimeter to Post #4 on the back of your switch (you may want to use an alligator clip to secure the lead to the post). Push the switch away from Post #4, towards post #3 and Post #6. Your multimeter should read 0.0 ohms. Move the black lead from Post #4 to Post #6. Push the switch away from Post #6, towards Post #1 and Post #4. Your multimeter should read 0.0 ohms.

### Slide 29

- Testing a Switch
- If any of the four readings are ever higher than 0.0 (with a slow increase to somewhere in the 0.4 ohms range), your switch is bad. Even if 3 readings are good, and one reading is bad, your switch will only function in one direction. You can try to spray contact cleaner on the switch to remove corrosion, but you will probably need to replace the switch.
- Video: Testing a DPDT Switch

### Slide 30

- Testing for Broken Circuits in the AngelFish Controller

### Slide 31

- Tracing Voltage Through the AngelFish
- Turn the multimeter to Volts DC. The black lead from the multimeter can be attached to the black banana plug port on the back of the Powerworks power supply (partially unscrew the port, insert your black lead into the opening, then screw the port tight against the lead to secure it in place). Alternatively, you can use the point where the black wire comes into .

### Slide 32

- Tracing Voltage Through the AngelFish
- Take care when inserting the red lead into your circuit. If you are not careful and bridge across two terminal rings with your lead, you can cause a short circuit and damage your control box. TEST POINTS: Place your meter’s red lead at each point. Test Point A: 12V+ Power In, Switch #1 Test Point B: 12V+ Power In, Switch #2 Test Point C: 12V+ Power In, Switch #3 Push the switch for each motor in both directions and test at: Test Point D and E: Tether connections to Switch #1 Test Point F and G: Tether connections to Switch #2 Test Point H and I: Tether connections to Switch #3

### Slide 33

- Tracing Voltage Through the AngelFish

### Slide 34

- Tracing Voltage Through the AngelFish
- You should measure 12V nominal at each of test points A, B and C if your AngelFish controller is working properly. For test points D through I, the multimeter will read 12V when you push the switch one way, and -12V when you push the switch the other way. Your supply voltage should be in the 12.4 to 14.5 volt range, which qualifies as 12V nominal. Note that the Powerworks power supply provides approximately 14.1 volts; that should be your approximate voltage reading. If you do not read 12 volts at these points, check your connections and make sure your terminal rings are securely crimped to the wire.

