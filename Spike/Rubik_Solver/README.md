# Rubik's Cube solver with a five-face scan

A program for [PrimeCuber](https://mindcuber.com/primecuber/primecuber.html), the LEGO SPIKE Prime robot by David Gilday that solves the Rubik's Cube. This version scans five faces instead of six and works out the last one, so the scan takes less time.

The robot, the solving method and the original program are David Gilday's work. This is a modified version of PrimeCuber v2p1.

**Building instructions:** <https://mindcuber.com/primecuber/PrimeCuber-v1p0.pdf> (PDF, 25 MB, on David Gilday's website)

## Contents

| File | Description |
| --- | --- |
| [Rubik_5face.llsp3](Rubik_5face.llsp3) | The program as a LEGO Education SPIKE app project |
| [Rubik_5face.py](Rubik_5face.py) | The same program as plain Python, to read it without the app |

## What you need

- LEGO Education SPIKE Prime set (45678)
- The robot, built with David Gilday's [PrimeCuber building instructions (PDF, 25 MB)](https://mindcuber.com/primecuber/PrimeCuber-v1p0.pdf)
- The LEGO Education SPIKE app, version 3
- A standard 3×3 Rubik's Cube

| Port | Device |
| --- | --- |
| A | Color sensor |
| B | Scan motor (moves the color sensor) |
| C | Distance sensor |
| D | Turntable motor |
| F | Tilt motor |

## How to run it

1. Open `Rubik_5face.llsp3` in the SPIKE app and connect the hub.
2. Put the cube in the robot and line up the turntable. Do this **before** starting: this version does not wait for the cube to be inserted.
3. Start the program. The robot scans the cube, solves it and stops.

If something is not connected, a pixel lights up on the hub and the console shows which port to check.

## If the SPIKE app does not recognize the hub

The SPIKE app only works with LEGO's own firmware on the hub. If the hub has [Pybricks](https://pybricks.com) firmware, or another program is using it, the app does not see it.

**First, check the USB cable.** Make sure the cable is pushed fully into both the hub and the computer. A loose cable looks like a connection problem: the SPIKE app keeps showing its spinning "connecting" animation, and Windows does not see the hub at all (no device sound, nothing new in Device Manager). Also use a cable that carries data, not a charge-only cable.

**1. Free the connection.** Only one program can use the hub at a time. Close any browser tab connected to the hub (such as [code.pybricks.com](https://code.pybricks.com)), close the SPIKE app completely (in Task Manager, if needed), unplug the hub, and turn it off and on again.

**2. Restore LEGO's firmware.** If the hub has Pybricks firmware:

1. Open [code.pybricks.com](https://code.pybricks.com) in Edge or Chrome.
2. Open the **Tools** menu and click **Restore official LEGO firmware**.
3. Choose the SPIKE Prime / MINDSTORMS Robot Inventor hub and follow the on-screen steps. To put the hub in update mode, turn it off, hold the Bluetooth button while plugging in the USB cable, and release it when the Bluetooth light flashes in different colors.
4. Select the hub, click **Connect** and wait until the update finishes. Do not unplug the hub during the update.

**3. If Pybricks says "No compatible devices found" (Windows).** Windows has no driver for the hub in update mode. In Device Manager it appears as "LEGO Technic Large Hub in DFU Mode" with error code 28. Install the driver with [Zadig](https://zadig.akeo.ie):

1. Put the hub in update mode, then download and run Zadig.
2. Choose **LEGO Technic Large Hub in DFU Mode**. If it is not listed, open **Options → List All Devices**.
3. Check that the USB ID is **0694 0011**, so that you do not replace the driver of another device.
4. Select **WinUSB** and click **Install Driver**.
5. Go back to step 2 and restore the firmware.

This is only needed once per computer. Afterwards, connect the hub in the SPIKE app with a USB cable and accept the hub update if the app offers it.

To use Pybricks programs again later, install Pybricks the same way from **Tools → Install Pybricks Firmware** ([guide](https://pybricks.com/learn/getting-started/install-pybricks/)).

## What is different from the original

| | Original v2p1 | This version |
| --- | --- | --- |
| Faces scanned | 6 | 5, plus the last one when needed |
| Start | Waits for a cube to be inserted | The cube must already be in place |
| After solving | Waits for the next cube | Scans all six faces to check the cube is solved, solves again if not, then stops |
| Scan speed | Starts from the same speed each time | Remembers the speed that worked |
| Scramble option | Yes | No |

**How the check scan works.** After the last move, the robot scans all six faces of the real cube. If every face is one color, it shows "Solved!!". If not, for example because a turn slipped or a color was misread, the console shows how many stickers are out of place and the cube as it was read. The robot then solves again from that scan, without scanning a second time. It stops after `MAX_SOLVE_ATTEMPTS` tries (3) and shows "Not solved". The check adds one six-face scan to each solve.

**How the five-face scan works.** The stickers on five faces are usually enough to know what is on the sixth. The program calculates it with four different color settings. It scans the sixth face as well if more than one cube is possible or if the settings disagree. In simulations, about 1 in 10 well-mixed cubes needed the sixth face even with perfect color readings.

## Adjustments

These settings are in the robot control part, near the end of the program:

| Problem | Change |
| --- | --- |
| The cube is sometimes left unsolved | `USE_FIVE_FACES = False`, to always scan six faces |
| The final check takes too long | `VERIFY_SOLVE = False` ("Solved!!" then only means that all the moves were made) |
| Colors are misread | Lower `SCAN_TURN_SPEED` |
| Many "Scan speed" lines in the console | Raise `SCAN_START_PAUSE_MS` (150 in the previous version) |
| The robot scans more slowly than it could | Set `SCAN_SPEED_PROBE = 10` for a few runs |
| The cube is thrown or moved when tilting | Lower `TILT_ACCELERATION` |
| Faces are misaligned after turning | Lower `TURN_ACCELERATION` |

**Fewer moves (optional).** The author offers large lookup tables that reduce the average solution from about 42 to about 31 moves. They are 40 small programs in the [PrimeCuber v2p1 download (ZIP)](https://mindcuber.com/primecuber/PrimeCuber-v2p1.zip), run one by one in order. This version uses them automatically if they are installed.

## Status

Tested on the robot in December 2026 with the SPIKE app 3.6: the robot scanned and solved the cube. The changes were also checked in simulations with thousands of cubes.

## Limitations

- Five faces give less protection against misread colors than six. A misread edge sticker can occasionally still look like a valid cube, and the robot then makes the wrong moves.
- The check scan reads the colors again. A cube that is not solved could still pass it only if a color is misread in a way that hides the mistake, which is unlikely.

## Sources

| Source | Used for |
| --- | --- |
| [Install Pybricks and restore the original firmware](https://pybricks.com/learn/getting-started/install-pybricks/), Pybricks | Switching the hub's firmware |
| [Zadig](https://zadig.akeo.ie) | USB driver for the hub in update mode on Windows |
| [PrimeCuber](https://mindcuber.com/primecuber/primecuber.html), David Gilday (mindcuber.com) | Robot design, building instructions, original program and lookup tables |
| [Primecuber - The LEGO SPIKE Prime Rubik's cube solver](https://www.youtube.com/watch?v=4PlHQtcdYII), Antons Mindstorms | Video about the robot |
| [PrimeCuber with LEGO® Education SPIKE™ Prime](https://www.youtube.com/watch?v=9Zdzz665-JE), Yellow Brick Lab | Video about the robot |
| [SPIKE 3 Python documentation](https://tuftsceeo.github.io/SPIKEPythonDocs/SPIKE3.html), Tufts CEEO | Motor, sensor and hub commands |

## License

The original software is © 2021-2023 David Gilday and "may be used for any non-commercial purpose providing that the original author is acknowledged". The same condition applies to this modified version. The building instructions and the original download are linked, not copied.

LEGO® and SPIKE™ are trademarks of the LEGO Group, and Rubik's Cube is a trademark of Rubik's Brand Limited. Neither company sponsors, authorizes or endorses this project.
