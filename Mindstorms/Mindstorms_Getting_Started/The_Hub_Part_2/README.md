# The Hub - Part 2

SPIKE App 3 Python version of the Robot Inventor "Getting Started" lesson
**"Getting Started - The Hub - Part 2"**.

This lesson does not use a model: you only need the hub. There are no building instructions.

## What it does

Each time you turn the hub so that its **front** side faces up, the hub beeps once
(note 60, middle C, about 262 Hz, for 0.2 seconds). The program keeps waiting for this until you stop it.

To help you check it, "Hi" scrolls on the light matrix when the program starts, and the SPIKE App console prints
which side faces up each time you turn the hub (for example "Up face: FRONT").

## Ports

Nothing needs to be connected. Any motors or sensors on ports A-F are ignored.

## Open the ready-made project (`The_Hub_Part_2.llsp3`)

1. Open the LEGO Education SPIKE App 3.
2. Use the app's **Open** command (in the desktop app: **File > Open**) and choose `The_Hub_Part_2.llsp3` from this folder. It opens as a Python project that already holds the code of `The_Hub_Part_2.py`.
3. Connect the hub (USB or Bluetooth), connect the parts listed in the ports table, pick a program slot and press **Run**. Press the hub center button or **Stop** to end.

If you prefer, the steps below do the same by pasting `The_Hub_Part_2.py` into a new Python project.

## How to run it in the SPIKE app

1. Connect the hub to the LEGO Education SPIKE App 3.
2. Open the `.llsp3` file in this folder if there is one. Otherwise create a new
   **Python** project and paste in the whole content of `The_Hub_Part_2.py`.
3. Press the play button in the app, then turn the hub. The center button on the hub stops the program.

## Differences from the original

- The event hat "when hub orientation is front" is a loop that checks `motion_sensor.up_face()` every 50 ms and
  beeps when the face changes to `motion_sensor.FRONT`. It also beeps once at the start if the hub already has its
  front side up. It is assumed that the SPIKE face name FRONT matches the Robot Inventor "front"; if the hub beeps
  on a different side, change `WANTED_FACE` at the top of the program.
- Note 60 is played as 262 Hz (`BEEP_HZ`).
- Added (not in the original): the "Hi" at start and the console printout of the up face. Set `SHOW_HELP = False`
  at the top of the program to remove both.

Original project: Robot Inventor "Getting Started - The Hub - Part 2".
