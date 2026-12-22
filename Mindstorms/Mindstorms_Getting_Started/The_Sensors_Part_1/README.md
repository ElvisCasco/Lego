# The Sensors - Part 1 (Color Sensor)

Original mission: "Getting Started - The Sensors - Part 1" (Robot Inventor app, Getting Started activities, program slot 0).
No mission code is shown for this lesson. Brief: "Learn how to use the sensors as inputs for your programs."

No model needed. When the color sensor on port A sees red, the hub's center button light turns green.
Put a red LEGO brick in front of the sensor to try it.

## Ports

| Port | Part |
|------|------|
| A | Color sensor |


**Any port works.** The program looks for the part on every port (the lesson's port first), as Robot Inventor did, and prints the port it found in the SPIKE App console. If the part isn't plugged in, the hub shows "No ..." on the light matrix instead of stopping with an error.

## Open the ready-made project (`The_Sensors_Part_1.llsp3`)

1. Open the LEGO Education SPIKE App 3.
2. Use the app's **Open** command (in the desktop app: **File > Open**) and choose `The_Sensors_Part_1.llsp3` from this folder. It opens as a Python project that already holds the code of `The_Sensors_Part_1.py`.
3. Connect the hub (USB or Bluetooth), connect the parts listed in the ports table, pick a program slot and press **Run**. Press the hub center button or **Stop** to end.

If you prefer, the steps below do the same by pasting `The_Sensors_Part_1.py` into a new Python project.

## How to run it in the SPIKE app

1. Open the LEGO Education SPIKE App 3, start a new **Python** project for SPIKE Prime and connect the hub.
2. Replace the editor contents with the contents of `The_Sensors_Part_1.py` (or open the `.llsp3` file if there is one).
3. Connect the parts listed in the ports table and press **Run**. Press the hub center button or **Stop** to end.

## Differences from the original

- The lesson has two steps: first the light turns red, then you change it to green. The program uses the final step
  (green); set `LIGHT_COLOR = color.RED` for the first step.
- The "when color is red" event is a loop that waits for red, sets the light, then waits for red to go away before it
  can fire again.
- Center button light = `hub.light.color(light.POWER, ...)`. Robot Inventor green (code 5) is `color.GREEN` in SPIKE 3.
- The light stays green after the red object is removed, as in the original (nothing turns it back).
