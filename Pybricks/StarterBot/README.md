# StarterBot with a wireless lever remote

The [Pybricks StarterBot](https://pybricks.com/learn/building-a-robot/spike-prime/) for LEGO SPIKE Prime, driven by a second hub that works as a remote control. The remote has two motors used as levers that return to center. While you drive, the robot also reacts to obstacles and to red and yellow blocks.

## Contents

| File | Description |
| --- | --- |
| [starterbot_remote_RemoteX.py](starterbot_remote_RemoteX.py) | Program for the remote (**RemoteX**): reads the two levers and broadcasts their angles |
| [starterbot_remote_RobotX_arcade.py](starterbot_remote_RobotX_arcade.py) | Program for the robot (**RobotX**): receives the angles, drives, and reacts to the sensors |
| [starterbot_remote.io](starterbot_remote.io) | 3D model of the remote, for [BrickLink Studio](https://www.bricklink.com/v3/studio/download.page) |
| [starterbot_remote_instructions.pdf](starterbot_remote_instructions.pdf) | One-page operating guide (not building steps) |

The robot's building instructions are on the [Pybricks website](https://pybricks.com/learn/building-a-robot/spike-prime/).

## What you need

- The StarterBot, built from the LEGO Education SPIKE Prime set (45678)
- A second SPIKE Prime hub and two more motors for the remote
- Pybricks firmware 4.0 or later on both hubs, which the `BLERadio` class requires

| Port | RobotX (robot) | RemoteX (remote) |
| --- | --- | --- |
| A | Left drive motor | |
| B | Right drive motor | |
| C | Color sensor | |
| D | Distance sensor | |
| E | | Left lever |
| F | | Right lever |

## How to run it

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

If the sensors do not react, check that the color sensor is on port C and the distance sensor is on port D. The operating guide also mentions a sensor test program, which is not included here.

## Sources

| Source | Used for |
| --- | --- |
| [SPIKE Prime StarterBot](https://pybricks.com/learn/building-a-robot/spike-prime/), Pybricks | Robot design and building instructions |
| [setup_prime.py](https://pybricks.com/assets/programs/setup_prime.py), Pybricks | Starter program: ports and motor directions |
| [Remote controlling LEGO Technic Mars Rover Perseverance](https://www.antonsmindstorms.com/2023/11/16/remote-controlling-lego-technic-mars-rover-perseverance-with-mindstorms-robot-inventor/), Anton's Mindstorms | Basis for the lever remote: self-centering motors, deadzone and speed scaling |
| [Messaging documentation](https://docs.pybricks.com/en/latest/messaging/index.html), Pybricks | `BLERadio` reference for hub-to-hub communication |

Further reading: [Hub to hub communication using data broadcasting](https://pybricks.com/projects/tutorials/wireless/hub-to-hub/broadcast/) and [Learn Pybricks](https://pybricks.com/learn/).

The Pybricks building instructions and starter program are linked rather than copied, because [Pybricks reserves all rights](https://pybricks.com/legal/) to its website content.

LEGO® is a trademark of the LEGO Group, which does not sponsor, authorize or endorse this project.
