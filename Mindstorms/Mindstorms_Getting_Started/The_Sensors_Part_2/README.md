# The Sensors - Part 2 (Distance Sensor)

Original mission: "Getting Started - The Sensors - Part 2" (Robot Inventor app, Getting Started activities, program slot 0).
No mission code is shown for this lesson. Lesson text: "Learn how to use the Distance Sensor."

No model needed. When your hand comes closer than 8 % (16 cm) to the distance sensor on port A,
all four lights around the sensor's eyes turn on at full brightness.

## Ports

| Port | Part |
|------|------|
| A | Distance sensor |


**Any port works.** The program looks for the part on every port (the lesson's port first), as Robot Inventor did, and prints the port it found in the SPIKE App console. If the part isn't plugged in, the hub shows "No ..." on the light matrix instead of stopping with an error.

## Open the ready-made project (`The_Sensors_Part_2.llsp3`)

1. Open the LEGO Education SPIKE App 3.
2. Use the app's **Open** command (in the desktop app: **File > Open**) and choose `The_Sensors_Part_2.llsp3` from this folder. It opens as a Python project that already holds the code of `The_Sensors_Part_2.py`.
3. Connect the hub (USB or Bluetooth), connect the parts listed in the ports table, pick a program slot and press **Run**. Press the hub center button or **Stop** to end.

If you prefer, the steps below do the same by pasting `The_Sensors_Part_2.py` into a new Python project.

## How to run it in the SPIKE app

1. Open the LEGO Education SPIKE App 3, start a new **Python** project for SPIKE Prime and connect the hub.
2. Replace the editor contents with the contents of `The_Sensors_Part_2.py` (or open the `.llsp3` file if there is one).
3. Connect the parts listed in the ports table and press **Run**. Press the hub center button or **Stop** to end.

## Differences from the original

- Distance in %: Robot Inventor measures 0-100 % over 0-200 cm (the app's own help says 20 % = 40 cm),
  so 8 % = 16 cm = 160 mm. When the sensor sees nothing it returns -1, which counts as "not closer".
- The "when distance" event is a loop that waits until something is closer, lights up the sensor, then waits
  until it moves away before it can fire again.
- The lights stay on afterwards, as in the original. The lesson's last step (choose lights to turn off) is done by
  putting 0 in `LIGHTS`.
