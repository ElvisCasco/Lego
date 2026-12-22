# Icon Blocks - Part 2 (Sensor and Motor)

Original mission: "Getting Started - Icon Blocks - Part 2" (Robot Inventor app, Getting Started activities, program slot 0).
No mission code is shown for this lesson. Lesson text: "Use Icon Blocks to make a motor react to when you wave your hand
in front of the Distance Sensor."

No model needed. When your hand comes closer than 20 % (40 cm) to the distance sensor, the motor turns one rotation
clockwise and then one rotation counterclockwise. Change `DISTANCE_PCT` to try other distances (the lesson's slider).
Icon blocks are simplified blocks; here they are written as the same sensor and motor commands in Python.

## Ports

| Port | Part |
|------|------|
| A | Distance sensor |
| B | Motor (every motor plugged in runs, like the icon block) |


**Any port works.** The program looks for the part on every port (the lesson's port first), as Robot Inventor did, and prints the port it found in the SPIKE App console. If the part isn't plugged in, the hub shows "No ..." on the light matrix instead of stopping with an error.

## Open the ready-made project (`Icon_Blocks_Part_2_Sensor_and_Motor.llsp3`)

1. Open the LEGO Education SPIKE App 3.
2. Use the app's **Open** command (in the desktop app: **File > Open**) and choose `Icon_Blocks_Part_2_Sensor_and_Motor.llsp3` from this folder. It opens as a Python project that already holds the code of `Icon_Blocks_Part_2_Sensor_and_Motor.py`.
3. Connect the hub (USB or Bluetooth), connect the parts listed in the ports table, pick a program slot and press **Run**. Press the hub center button or **Stop** to end.

If you prefer, the steps below do the same by pasting `Icon_Blocks_Part_2_Sensor_and_Motor.py` into a new Python project.

## How to run it in the SPIKE app

1. Open the LEGO Education SPIKE App 3, start a new **Python** project for SPIKE Prime and connect the hub.
2. Replace the editor contents with the contents of `Icon_Blocks_Part_2_Sensor_and_Motor.py` (or open the `.llsp3` file if there is one).
3. Connect the parts listed in the ports table and press **Run**. Press the hub center button or **Stop** to end.

## Differences from the original

- Icon blocks have no port setting: the motor blocks run all motors on the hub. The program runs every motor it finds
  on any port; the distance sensor can be on any port too.
- Distance slider: % of 200 cm (the app's help: 20 % = 40 cm), so 20 % = 400 mm. "Nothing seen" (-1) does not trigger.
- Motor speed: the Robot Inventor default of 75 % (825 deg/s) is assumed for icon motor blocks.
- The event fires again only after the hand has moved away and come back.
