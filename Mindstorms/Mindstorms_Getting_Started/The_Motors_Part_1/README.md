# The Motors - Part 1

Original mission: "Getting Started - The Motors - Part 1" (Robot Inventor app, Getting Started activities, program slot 0).
No mission code is shown for this lesson in the app content. Brief: "Learn how to use different blocks to make your motors move."

This lesson does not need a model: it uses loose motors and the hub. The program starts the motors clockwise
at 75 % speed and keeps them running until you stop the program.

## Ports

| Port | Part |
|------|------|
| Any | Up to four motors ("select all four motors"); the first half of the lesson uses one motor on A |

Every port is tried and ports with no motor are skipped, so the motors can be on any ports.

## Open the ready-made project (`The_Motors_Part_1.llsp3`)

1. Open the LEGO Education SPIKE App 3.
2. Use the app's **Open** command (in the desktop app: **File > Open**) and choose `The_Motors_Part_1.llsp3` from this folder. It opens as a Python project that already holds the code of `The_Motors_Part_1.py`.
3. Connect the hub (USB or Bluetooth), connect the parts listed in the ports table, pick a program slot and press **Run**. Press the hub center button or **Stop** to end.

If you prefer, the steps below do the same by pasting `The_Motors_Part_1.py` into a new Python project.

## How to run it in the SPIKE app

1. Open the LEGO Education SPIKE App 3, start a new **Python** project for SPIKE Prime and connect the hub.
2. Replace the editor contents with the contents of `The_Motors_Part_1.py` (or open the `.llsp3` file if there is one).
3. Connect the parts listed in the ports table and press **Run**. Press the hub center button or **Stop** to end.

## Differences from the original

- The stored block uses port A; the lesson then switches the dropdown to all four motors. The program runs every motor it finds on ports A-F
  (edit `MOTOR_PORTS` to `[port.A]` for the first half).
- Speed: the Robot Inventor default of 75 % is turned into 825 degrees per second (100 % = 1100 deg/s).
- The program stays running (an idle loop) so the motors keep turning until Stop, like the block program.
