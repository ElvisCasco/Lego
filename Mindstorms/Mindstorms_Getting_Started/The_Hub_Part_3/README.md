# The Hub - Part 3

SPIKE App 3 Python version of the Robot Inventor "Getting Started" lesson
**"Getting Started - The Hub - Part 3"**.

The Robot Inventor app's program for Part 3 has exactly the same blocks as Part 1 (its code stack is even named
"Part 1"), so this program is the same as `The_Hub_Part_1`. In the app, Part 3 is the step where you change
the image and the beep yourself: edit `SMILEY` and `BEEP_HZ` to do the same.

Lesson brief (from Part 1): "Program your Hub to play sounds and display an image."

This lesson does not use a model: you only need the hub. There are no building instructions.

## What it does

1. Shows a smiley face on the light matrix.
2. Starts a tone (note 60, middle C, about 262 Hz). The tone keeps sounding until you stop the program.

## Ports

Nothing needs to be connected. Any motors or sensors on ports A-F are ignored.

## Open the ready-made project (`The_Hub_Part_3.llsp3`)

1. Open the LEGO Education SPIKE App 3.
2. Use the app's **Open** command (in the desktop app: **File > Open**) and choose `The_Hub_Part_3.llsp3` from this folder. It opens as a Python project that already holds the code of `The_Hub_Part_3.py`.
3. Connect the hub (USB or Bluetooth), connect the parts listed in the ports table, pick a program slot and press **Run**. Press the hub center button or **Stop** to end.

If you prefer, the steps below do the same by pasting `The_Hub_Part_3.py` into a new Python project.

## How to run it in the SPIKE app

1. Connect the hub to the LEGO Education SPIKE App 3.
2. Open the `.llsp3` file in this folder if there is one. Otherwise create a new
   **Python** project and paste in the whole content of `The_Hub_Part_3.py`.
3. Press the play button in the app. The center button on the hub stops the program (and the tone).

## Differences from the original

- "Start playing beep 60" starts a tone that does not stop by itself. SPIKE 3 Python can only beep for a set time,
  so the program repeats 1-second beeps of the same note until it is stopped (there may be a tiny gap between
  them). Set `KEEP_BEEPING = False` at the top for a single 1-second beep.
- Note 60 is played as 262 Hz (`BEEP_HZ`).
- The image `9909999099000009000909990` (brightness digits 0-9) is shown with 9 = 100 % brightness.

Original project: Robot Inventor "Getting Started - The Hub - Part 3".
