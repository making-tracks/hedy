# Hedy's Learning Log

## 26 December 2026 | Study 01: Detecting infrared signals

Today I wanted to establish whether I could detect the 
infrared signals from the original remote controls for 
my garden cubes.

### Getting started

My first challenge was identifying the infrared receiver 
amongst the components in my SunFounder kit. It looked 
very similar to a transistor and had no identifying 
markings. Enlarged photographs and the manufacturer's 
documentation helped me distinguish between them.

I decided to use the SparkFun RP2350 IoT RedBoard for 
this project. I really like the SparkFun kit. Having 
secured the RedBoard to its mounting plate and stuck 
down the breadboard, I felt much more confident handling 
the equipment. A stable working platform makes a 
difference.

Initially, my MacBook could not see the RedBoard. The board 
was receiving power, but the USB cable appeared to be 
the problem. Finding another data cable resolved this 
and I successfully established communication through 
Thonny using the generic MicroPython interpreter.

### Constructing the circuit

This was undoubtedly the most challenging part of 
today's experiment.

Without guidance, I had very little idea where to 
plug in the components and wires. 

A colour-coded physical pinout diagram was particularly 
helpful. There is a considerable difference between 
understanding a circuit diagram and knowing where to 
physically put a wire.

My final connections were:

| Receiver | RedBoard | Wire |
| --- | --- | --- |
| Signal | GPIO 28 | Blue |
| Ground | GND | Black |
| Power | 3V3 | Red |

I need more construction practice. I would like to 
dismantle and reconstruct this circuit independently, 
using the diagram as a reference.

### The experiment

The infrared receiver detects bursts of infrared light 
and converts them into electrical signals. My Python 
programme counted falling edges in the signal during 
a three-second listening period.

I began with a baseline trial, during which I did not 
press either remote control.

I then used the SunFounder remote as a positive control 
before investigating the original cube remote.

| Condition | Falling edges |
| --- | ---: |
| Baseline | 0 |
| SunFounder remote, red power button | 40 |

I was particularly pleased when the original cube 
remote also produced readings.

The following readings were recorded while investigating 
the buttons on the cube remote:

48, 46, 40, 38, 42, 38, 40, 0, 40

These were exploratory observations rather than a 
systematic comparison of individual buttons.

### An unexpected observation

I had expected each button to produce a different 
number. Instead, many of the readings were quite similar.

Further experimentation suggested that the length of 
time I pressed a button influenced the number of 
falling edges recorded. Longer presses appeared to 
produce higher counts.

This is consistent with the remote transmitting an 
initial command followed by repeat signals, although 
I have not yet established the precise transmission 
pattern.

I now understand that simply counting signal 
transitions is insufficient to distinguish between 
different commands. I need to investigate the timing 
and duration of the pulses.

### Reflections

I enjoyed today's experiment considerably more than 
I might have expected, particularly the process of 
making observations and developing explanations for 
what I was seeing.

I am pleased that the original remote worked. These 
rather neglected garden cubes have already provided 
me with a surprisingly interesting opportunity to learn.

### Next steps

- Investigate the relationship between button-press 
  duration and signal counts.
- Develop a programme to measure pulse timings.
- Begin investigating how individual commands are encoded.
