# The Motors - Part 2 (Motor Speed)

Original mission: "Getting Started - The Motors - Part 2" (Robot Inventor app, Getting Started activities, program slot 0).
No mission code is shown for this lesson. Lesson text: "Learn how to make a motor go faster or slower."

No model needed. The program sets the speed of the motor on port A to 75 % and starts it clockwise; it keeps
running until you stop the program. Change `MOTOR_SPEED_PCT` (-100 to 100) to try other speeds, as the lesson asks.

## Ports

| Port | Part |
|------|------|
| A | Motor |

## Open the ready-made project (`The_Motors_Part_2.llsp3`)

1. Open the LEGO Education SPIKE App 3.
2. Use the app's **Open** command (in the desktop app: **File > Open**) and choose `The_Motors_Part_2.llsp3` from this folder. It opens as a Python project that already holds the code of `The_Motors_Part_2.py`.
3. Connect the hub (USB or Bluetooth), connect the parts listed in the ports table, pick a program slot and press **Run**. Press the hub center button or **Stop** to end.

If you prefer, the steps below do the same by pasting `The_Motors_Part_2.py` into a new Python project.

## How to run it in the SPIKE app

1. Open the LEGO Education SPIKE App 3, start a new **Python** project for SPIKE Prime and connect the hub.
2. Replace the editor contents with the contents of `The_Motors_Part_2.py` (or open the `.llsp3` file if there is one).
3. Connect the parts listed in the ports table and press **Run**. Press the hub center button or **Stop** to end.

## Differences from the original

- Speed in % is turned into degrees per second with 100 % = 1100 deg/s (75 % = 825 deg/s).
- The program stays running (an idle loop) so the motor keeps turning until Stop, like the block program.
