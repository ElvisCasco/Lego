# Mars Exploration Rover: autonomous programs

Programs that make the rover drive on its own, with no remote control. It avoids obstacles and looks for red and cyan "Mars rocks" with its color sensor.

| Program | Platform | Hub firmware |
| --- | --- | --- |
| [Pybricks_Rover.py](Pybricks_Rover.py) | [Pybricks Code](https://code.pybricks.com) | [Pybricks](https://pybricks.com/learn/getting-started/install-pybricks/) |
| [Spike_Rover.py](Spike_Rover.py) and [Spike_Rover.llsp3](Spike_Rover.llsp3) | [LEGO Education SPIKE App](https://education.lego.com/en-us/downloads/spike-app/software/) 3 | LEGO (SPIKE) |

Build the rover first from [exploration-rover.pdf](https://pybricks.com/projects/sets/mindstorms-robot-inventor/fan-inventions/exploration-rover/exploration-rover.pdf), on the Pybricks website. The ports are listed in the [main README](../README.md#ports).

## With Pybricks: `Pybricks_Rover.py`

This is the Pybricks Exploration Rover program, with two commands updated for current Pybricks firmware: `Color.NONE` instead of `None` in `detectable_colors()`, and `display.icon()` instead of `display.image()`. The original program stops with "TypeError: can't convert NoneType to Color" on current firmware.

1. Open [code.pybricks.com](https://code.pybricks.com) in Chrome or Edge.
2. Turn on the rover hub, click the Bluetooth button and choose the hub.
3. Import `Pybricks_Rover.py`, or create a new program and paste the file in. If Pybricks Code already has an older copy with the same name, delete it first: Pybricks Code keeps its own copy of each program, and an old copy would still give the error above.
4. Put the rover on the floor in an open space, with the color sensor at its lowest point, pointing at the floor. It measures the floor color first, so that a wooden floor is not taken for a red rock.
5. Press **Run**. To stop, press **Stop** or the hub's center button.

What the rover does:

1. Shows a beating heart and drives straight ahead.
2. Drives until something is closer than 50 cm or it sees a red or cyan rock.
3. For a rock, it stops and swings its scan arm for 5 seconds, beeping and showing a circle while it sees the rock color.
4. It then backs up for 2 seconds, turns for 2 seconds, and drives on.

## With the SPIKE App: `Spike_Rover.py`

The same rover, written for SPIKE App 3 Python, for a hub with LEGO's firmware.

If the hub has Pybricks firmware, the SPIKE App loses the Bluetooth connection straight away. Restore the LEGO firmware first (see [Switching firmware](../README.md#switching-firmware)), or use `Pybricks_Rover.py` with Pybricks.

### Open the ready-made project (`Spike_Rover.llsp3`)

1. Open the SPIKE App and choose **SPIKE Prime**.
2. Use the app's **Open** command (in the desktop app: **File > Open**) and choose `Spike_Rover.llsp3` from this folder. It opens as a Python project with the code of `Spike_Rover.py`.
3. Connect the hub, put the rover on the floor with the color sensor pointing down, and press **Run**.

Or create a new **Python** project and paste in `Spike_Rover.py`, replacing the template code.

Differences from the Pybricks version:
- **Floor color:** like the original, the rover reads the floor color at start, and a floor that matches a rock color does not count as a rock. If the floor itself is red, it shows "FLOOR RED" and stops, because it could not tell the red ball from the floor.
- **Red ball:** when it finds the red ball, it stops for good, smiles, plays a short tune and scrolls "I've found a rock!". Red and cyan rocks are still scanned as in the original.
- **Gears:** SPIKE Python does not handle gear ratios, so the rear motors are run 2.5 times faster in the code.

## Status

`Pybricks_Rover.py` works on the robot with current Pybricks firmware (December 2026). `Spike_Rover.py` was checked in a simulation of the SPIKE App commands and has not been tested on the robot yet.

## Sources

| Source | Used for |
| --- | --- |
| [Exploration Rover](https://pybricks.com/projects/sets/mindstorms-robot-inventor/fan-inventions/exploration-rover/), Pybricks | The original program |
| [LICENSE_Pybricks.txt](LICENSE_Pybricks.txt) | MIT License of the Pybricks program |
| [pybricks-projects: exploration-rover](https://github.com/pybricks/pybricks-projects/tree/master/sets/mindstorms-robot-inventor/fan-inventions/exploration-rover), Pybricks on GitHub | Source of `Pybricks_Rover.py` (`main.py`) |
| [Pybricks documentation](https://docs.pybricks.com/en/latest/) | `InventorHub`, `Motor`, `ColorSensor` and `UltrasonicSensor` |
| [SPIKE App 3 Python reference](https://spike.legoeducation.com/prime/help/lls-help-python), LEGO Education | The commands used by `Spike_Rover.py` |
