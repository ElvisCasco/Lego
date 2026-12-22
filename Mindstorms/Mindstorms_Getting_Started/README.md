# MINDSTORMS Robot Inventor: Getting Started lessons, in SPIKE Python

The ten "Getting Started" lessons of the LEGO MINDSTORMS Robot Inventor app (set 51515), rewritten in Python for the LEGO Education SPIKE App 3.

LEGO has retired Robot Inventor, and its app is no longer supported. The hub still works with the SPIKE App, but the SPIKE App cannot open Robot Inventor word-block programs. These rewrites let you follow the same lessons with a 51515 hub, or with a SPIKE Prime hub, running the SPIKE firmware.

The lessons need no model and no building instructions: only the hub, plus one loose motor or sensor in some of them.

## Lessons

| Lesson | What it does | What to connect |
| --- | --- | --- |
| [The Hub - Part 1](The_Hub_Part_1/) | Shows a smiley and plays a tone until you stop the program | Nothing |
| [The Hub - Part 2](The_Hub_Part_2/) | Beeps each time you turn the hub so that its front side faces up | Nothing |
| [The Hub - Part 3](The_Hub_Part_3/) | Same blocks as Part 1, stored by the app as a separate lesson | Nothing |
| [The Motors - Part 1](The_Motors_Part_1/) | Starts the motors at 75 % and keeps them running | Motors, any ports |
| [The Motors - Part 2](The_Motors_Part_2/) | Sets the motor speed, then starts the motor | Motor on A |
| [The Motors - Part 3](The_Motors_Part_3/) | Turns the motor one rotation, then ends | Motor on A |
| [The Sensors - Part 1](The_Sensors_Part_1/) | When the color sensor sees red, the center button light turns green | Color sensor, any port |
| [The Sensors - Part 2](The_Sensors_Part_2/) | When something is closer than 16 cm, the distance sensor lights come on | Distance sensor, any port |
| [Icon Blocks - Part 1](Icon_Blocks_Part_1/) | Shows a smiley and plays a short sound | Nothing |
| [Icon Blocks - Part 2](Icon_Blocks_Part_2_Sensor_and_Motor/) | When something is closer than 40 cm, every motor turns one rotation each way | Distance sensor and a motor, any ports |

Each folder holds:
- `<Lesson>.py`: the Python program.
- `<Lesson>.llsp3`: the same program as a ready-made SPIKE App 3 project.
- `README.md`: what the lesson does, the ports, how to run it, and how it differs from the original.

All ten lessons were tested on a real hub.

## How to run a lesson

1. Install the [LEGO Education SPIKE App](https://education.lego.com/en-us/downloads/spike-app/software/) (version 3), or use the [web version](https://spike.legoeducation.com/).
2. Open the lesson's `.llsp3` file in the app. Alternatively, create a new **Python** project and paste in the `.py` file.
3. Connect the hub with USB or Bluetooth, and press **Run**. The hub's center button or the app's **Stop** button ends the program.

The hub must run LEGO's SPIKE firmware; the SPIKE App installs it when you connect. A hub that runs Pybricks must be switched back first: see [If the SPIKE app does not recognize the hub](../../Spike/Rubik_Solver/README.md#if-the-spike-app-does-not-recognize-the-hub).

## How the rewrites differ from the originals

- **Sounds:** the Robot Inventor app's sound effects are not available in SPIKE Python, so they are replaced by beep melodies.
- **Events:** "when ..." blocks become small loops that check the sensor every few milliseconds.
- **Distances:** the app gave distances in % of 200 cm, so 8 % is 16 cm and 20 % is 40 cm.
- **Speeds:** speeds in % become degrees per second, with 100 % = 1100 deg/s.
- **Ports:** the sensor lessons find their sensor on any port, as the original app did. If the sensor is missing, the hub shows "No ..." instead of stopping with an error.

Each lesson's README lists its own differences.

## Sources

| Source | Used for |
| --- | --- |
| LEGO MINDSTORMS Robot Inventor app, "Getting Started" activities | The original lessons. The block programs were read from the app's local content files and rewritten by hand. |
| [About MINDSTORMS Robot Inventor](https://www.lego.com/en-gb/service/help-topics/article/about-mindstorms-robot-inventor), LEGO | Retirement of Robot Inventor, and the advice to use the SPIKE App with the hub |
| [LEGO Education SPIKE App download](https://education.lego.com/en-us/downloads/spike-app/software/), LEGO Education | The app used to run the programs |
| [SPIKE App 3 Python reference](https://spike.legoeducation.com/prime/help/lls-help-python), LEGO Education | The Python API: `hub`, `motor`, `color_sensor`, `distance_sensor`, `runloop` |

LEGO® and MINDSTORMS® are trademarks of the LEGO Group, which does not sponsor, authorize or endorse this repository.
