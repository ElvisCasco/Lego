# Mars Exploration Rover: autonomous programs

Programs that make the rover drive on its own, with no remote control. It avoids obstacles and looks for red and cyan "Mars rocks" with its color sensor.

## The mission

The rover plays a small version of NASA's Perseverance mission: explore the ground and find interesting rocks to study. `Pybricks_Rover.py` names its two sensors after Perseverance's instruments:
- **Mastcam** (the distance sensor) looks ahead for obstacles.
- **SHERLOC** (the color sensor) looks down at the ground for rocks. On Perseverance, SHERLOC is on the robotic arm and studies rocks up close.

Put a few red or cyan objects on the floor to act as rocks, then start the program. The rover:

1. **Learns the ground.** It measures the floor color first, so the floor itself is never taken for a rock.
2. **Explores.** It drives straight ahead, showing a beating heart on the hub.
3. **Finds a rock.** When the color sensor sees red or cyan, the rover stops and swings its scan arm over the rock for 5 seconds. It beeps and shows a circle while it sees the rock color.
4. **Avoids obstacles.** After a rock, or when something is closer than 50 cm, it backs up for 2 seconds, turns for 2 seconds, and explores in a new direction.

With Pybricks it keeps exploring until you stop the program. The SPIKE App version adds an ending: when it finds the red ball, it stops, smiles, plays a tune and scrolls "I've found a rock!", and its mission is over.

## Programs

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

The rover then carries out the mission described in [The mission](#the-mission).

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
