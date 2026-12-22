# The Motors - Part 3 (More Motor Controls)

Original mission: "Getting Started - The Motors - Part 3" (Robot Inventor app, Getting Started activities, program slot 0).
No mission code is shown for this lesson. Brief: "Learn how to use different blocks to make your motors move."

No model needed. The motor on port A turns clockwise for 1 rotation at the default 75 % speed, then the program ends.
Change `ROTATIONS` to make it turn that many times, as the lesson asks.

## Ports

| Port | Part |
|------|------|
| A | Motor |

## Open the ready-made project (`The_Motors_Part_3.llsp3`)

1. Open the LEGO Education SPIKE App 3.
2. Use the app's **Open** command (in the desktop app: **File > Open**) and choose `The_Motors_Part_3.llsp3` from this folder. It opens as a Python project that already holds the code of `The_Motors_Part_3.py`.
3. Connect the hub (USB or Bluetooth), connect the parts listed in the ports table, pick a program slot and press **Run**. Press the hub center button or **Stop** to end.

If you prefer, the steps below do the same by pasting `The_Motors_Part_3.py` into a new Python project.

## How to run it in the SPIKE app

1. Open the LEGO Education SPIKE App 3, start a new **Python** project for SPIKE Prime and connect the hub.
2. Replace the editor contents with the contents of `The_Motors_Part_3.py` (or open the `.llsp3` file if there is one).
3. Connect the parts listed in the ports table and press **Run**. Press the hub center button or **Stop** to end.

## Differences from the original

- Speed: Robot Inventor default 75 % = 825 degrees per second (100 % = 1100 deg/s).
- 1 rotation = 360 degrees with `motor.run_for_degrees`; the motor brakes at the end (SPIKE 3 default).
