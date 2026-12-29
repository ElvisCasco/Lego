# StarterBot with a wireless lever remote

The [Pybricks StarterBot](https://pybricks.com/learn/building-a-robot/spike-prime/) for LEGO SPIKE Prime, driven by a second hub that works as a remote control. The remote has two motors used as levers that return to center. While you drive, the robot also reacts to obstacles and to red and yellow blocks.

## Contents

| File | Description |
| --- | --- |
| [setup_prime.py](setup_prime.py) | Starter program by Pybricks: checks the robot without the remote by driving in a square |
| [StarterBot_Spike.llsp3](StarterBot_Spike.llsp3) | SPIKE app version of the square test, for hubs with standard LEGO firmware |
| [starterbot_remote_RemoteX.py](starterbot_remote_RemoteX.py) | Program for the remote (**RemoteX**): reads the two levers and broadcasts their angles |
| [starterbot_remote_RobotX_arcade.py](starterbot_remote_RobotX_arcade.py) | Program for the robot (**RobotX**): receives the angles, drives, and reacts to the sensors |
| [starterbot_remote_building_instructions.io](starterbot_remote_building_instructions.io) | 3D model of the remote, for [BrickLink Studio](https://www.bricklink.com/v3/studio/download.page) |
| [starterbot_remote_building_instructions.pdf](starterbot_remote_building_instructions.pdf) | Building instructions for the remote: 11 steps on 11 pages, with a list of the 45 pieces, pulled-apart pictures, a view from below, and a last page with the cables and the program |
| [starterbot_remote_instructions.pdf](starterbot_remote_instructions.pdf) | Operating guide (4 pages): starting, ports, all the moves, the sensor reactions and what to do if something is wrong |

The robot's building instructions are on the [Pybricks website](https://pybricks.com/learn/building-a-robot/spike-prime/).

The remote's instructions show the teal MINDSTORMS Robot Inventor hub. The yellow SPIKE Prime hub has the same shape and ports, so either one works. Connect the left lever motor to port E and the right one to port F, as the last page shows.

## What you need

- The StarterBot, built from the LEGO Education SPIKE Prime set (45678)
- A second hub (SPIKE Prime or MINDSTORMS Robot Inventor) and two more medium motors for the remote
- Pybricks firmware 4.0 or later on both hubs, which the `BLERadio` class requires

| Port | RobotX (robot) | RemoteX (remote) |
| --- | --- | --- |
| A | Left drive motor | |
| B | Right drive motor | |
| C | Color sensor | |
| D | Distance sensor | |
| E | | Left lever |
| F | | Right lever |

## Test the robot first: `setup_prime.py`

This is the official Pybricks starter program, included unmodified. Use it to check a newly built robot before adding the remote. It runs on the robot hub alone and does two things:

1. **Sets up the robot.** It defines the motors on ports A and B, the color sensor on C and the distance sensor on D. It also sets the wheel diameter (56 mm) and the distance between the wheels (128 mm), which Pybricks uses to calculate distances and turns.
2. **Drives in a square.** It moves forward 250 mm and turns 90°, four times. The sensors are set up but not used.

To run it, place the robot on the floor with about half a meter of free space around it, connect to its hub in [Pybricks Code](https://code.pybricks.com) and start the program. If the robot does not drive in a square, check the motor cables on ports A and B.

The long first line of the file (`# pybricks blocks file:...`) stores the visual block version of the program for Pybricks Code. The Python code below it is what runs on the hub. The remote control programs do not need this file.

### SPIKE app version: `StarterBot_Spike.llsp3`

To switch a hub between Pybricks and LEGO's firmware, including the Windows driver fix for "No compatible devices found", see [If the SPIKE app does not recognize the hub](../../Spike/Rubik_Solver/README.md#if-the-spike-app-does-not-recognize-the-hub).

This project makes the robot drive the same square, written with LEGO's own Python commands. Use it if your hub has the standard LEGO firmware.

1. Open the file in the [LEGO Education SPIKE app](https://spike.legoeducation.com/) (version 3).
2. Connect the hub, place the robot on the floor and start the program.
3. If the corners are not 90°, adjust `TURN_CORRECTION` near the top: `1.05` turns 5% more, `0.95` turns 5% less.

A hub runs either LEGO firmware or Pybricks firmware, not both at once. The remote control and `setup_prime.py` need Pybricks firmware.

## How to run the remote control

1. Turn on both hubs and open [Pybricks Code](https://code.pybricks.com).
2. Connect to the remote hub and run `starterbot_remote_RemoteX.py`. Its light turns blue.
3. Connect to the robot hub and run `starterbot_remote_RobotX_arcade.py`. Its light is red when idle and green when it receives a lever movement.
4. Drive: the left lever is forward/reverse and the right lever is steering.

## How the robot behaves

| Situation | Reaction |
| --- | --- |
| Obstacle closer than about 18 cm | Backs up about 6 cm, then turns right |
| Red block | Nudges left |
| Yellow block | Nudges right |
| No signal from the remote | Drive motors stop; sensor reactions stay active |

## Adjustments

All settings are near the top of `starterbot_remote_RobotX_arcade.py`:

- `ACTIVE_PROFILE`: sensor tuning for the room's light, `"INDOOR"` (default), `"BRIGHT_LIGHT"` or `"LOW_LIGHT"`
- `THROTTLE_SIGN`, `TURN_SIGN`: change to `-1` if a control feels inverted
- `GAIN`, `MAX_SPEED`, `DEADZONE`: how strongly the robot responds to the levers

If the sensors do not react, check that the color sensor is on port C and the distance sensor is on port D.

## Sources

| Source | Used for |
| --- | --- |
| [SPIKE Prime StarterBot](https://pybricks.com/learn/building-a-robot/spike-prime/), Pybricks | Robot design and building instructions |
| [setup_prime.py](https://pybricks.com/assets/programs/setup_prime.py), Pybricks | Starter program, included here unmodified; also the basis for the ports and motor directions |
| [New moves with motors](https://education.lego.com/en-us/lessons/get-moving-with-motors/new-moves-with-motors/), LEGO Education | Python motor commands used in the SPIKE app version |
| [Remote controlling LEGO Technic Mars Rover Perseverance](https://www.antonsmindstorms.com/2023/11/16/remote-controlling-lego-technic-mars-rover-perseverance-with-mindstorms-robot-inventor/), Anton's Mindstorms | Basis for the lever remote: self-centering motors, deadzone and speed scaling |
| [Messaging documentation](https://docs.pybricks.com/en/latest/messaging/index.html), Pybricks | `BLERadio` reference for hub-to-hub communication |

Further reading: [Hub to hub communication using data broadcasting](https://pybricks.com/projects/tutorials/wireless/hub-to-hub/broadcast/) and [Learn Pybricks](https://pybricks.com/learn/).

`setup_prime.py` is © Pybricks and is included with credit to its authors. The building instructions are linked rather than copied. See the [Pybricks legal page](https://pybricks.com/legal/) for the terms that apply to its content.

LEGO® is a trademark of the LEGO Group, which does not sponsor, authorize or endorse this project.
