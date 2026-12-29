# Mars Exploration Rover: remote control

Drive the rover with a second hub that works as a remote control. The remote has two motors used as levers that spring back to the middle. While you drive, the rover still avoids obstacles and scans red and yellow "rocks". Everything here runs with [Pybricks](https://pybricks.com), because hub-to-hub messages only exist in Pybricks.

## The mission

The rover plays a small version of NASA's Perseverance mission: explore the ground and find interesting rocks to study. This time you are mission control: you drive, and the rover does the science. `rover_rx.py` names its two sensors after Perseverance's instruments:
- **Mastcam** (the distance sensor) looks ahead for obstacles.
- **SHERLOC** (the color sensor) looks down at the ground for rocks. On Perseverance, SHERLOC is on the robotic arm and studies rocks up close.

Put a few red or yellow objects on the floor to act as rocks, start the rover, then the remote. The rover:

1. **Learns the ground.** It measures the floor color first, so the floor itself is never taken for a rock. One short beep: ready.
2. **Explores where you send it.** You drive it with the levers, like the StarterBot. Two rising beeps when the remote connects.
3. **Finds a rock.** When the color sensor sees red or yellow, the rover takes over: it stops, plays three quick high beeps, scrolls "I've found a rock!" on the hub (and prints it in Pybricks Code) and swings its scan arm over the rock while the message scrolls, about 4 seconds. Then you drive on to the next rock.
4. **Avoids obstacles.** When something is closer than 18 cm, it plays a low beep, backs up for 0.7 seconds and turns right, then you take over again.

The mission goes on until you stop the program: see how many rocks you can find.

## Files

| File | What it is |
| --- | --- |
| [exploration_rover_remote_building_instructions.pdf](exploration_rover_remote_building_instructions.pdf) | Building instructions for the remote: 11 steps on 11 pages, with a list of the 45 pieces, pulled-apart pictures, a view from below, and a last page with the cables and the program. The same remote as the [StarterBot](../../StarterBot/README.md)'s |
| [exploration_rover_remote_building_instructions.io](exploration_rover_remote_building_instructions.io) | Studio model of the remote (45 pieces), for [BrickLink Studio](https://www.bricklink.com/v3/studio/download.page) |
| [exploration_rover_driving_guide.pdf](exploration_rover_driving_guide.pdf) | How to drive with the remote (8 pages): what the levers do (page 2), first-time setup (pages 3-4), every time you drive (page 5), all the moves (page 6), the rover's sounds and reactions (page 7), and what to do if something is wrong (page 8) |
| [remote_tx.py](remote_tx.py) | Program for the **remote** hub: reads the two levers and broadcasts their angles. Same as the StarterBot remote's program |
| [rover_rx.py](rover_rx.py) | Program for the **rover**: drives like the [StarterBot](../../StarterBot/README.md) (left lever = forward/back, right lever = steering), avoids obstacles and scans the rocks it finds |

Run `remote_tx.py` on the remote and `rover_rx.py` on the rover.

## What you need

- The rover, built from [Pybricks' building instructions](https://pybricks.com/projects/sets/mindstorms-robot-inventor/fan-inventions/exploration-rover/exploration-rover.pdf) ([ports](../README.md#ports))
- A second hub (SPIKE Prime or MINDSTORMS Robot Inventor) and two more medium motors for the remote
- [Pybricks firmware](https://pybricks.com/learn/getting-started/install-pybricks/) on both hubs. The programs work with Pybricks 4, where hub-to-hub messages use the `BLERadio` class, and with older Pybricks firmware
- [Pybricks Code](https://code.pybricks.com) in Chrome or Edge

## Build the remote

Follow `exploration_rover_remote_building_instructions.pdf`. Connect the left lever motor to port **E** and the right one to port **F**. Each lever's zero mark must point straight up when the lever is in the middle: that is the "stop" position. The remote is the same as the one for the StarterBot, so its program `starterbot_remote_RemoteX.py` works too.

## Driving: `rover_rx.py`

1. Put the rover on the floor with the color sensor at its lowest point, pointing at the floor.
2. Turn on both hubs and open Pybricks Code.
3. Connect to the **rover** hub and run `rover_rx.py`. Its light is orange while it measures the floor color, then red until it receives the remote.
4. Disconnect, connect to the **remote** hub and run `remote_tx.py`. The remote's light turns blue and the rover's turns green.
5. Drive as with the StarterBot: the left lever is forward/reverse, the right lever is steering. Let go of both to stop.

The rover tells you what happens with sounds, so you do not need to see the hub. The same messages also appear in the Pybricks Code window while the computer is connected to the rover:

| Situation | Sound | Reaction |
| --- | --- | --- |
| Program started, floor measured | One short beep | Ready for the remote |
| Remote connected | Two rising beeps | Hub light green |
| Obstacle closer than about 18 cm | One low beep | Stops, shows an X, backs up for 0.7 seconds, then turns right |
| Found a rock: red or yellow under the color sensor | Three quick high beeps | Stops, scrolls "I've found a rock!" on the hub (also printed in Pybricks Code) and swings the scan arm while it scrolls, about 4 seconds. Then you drive on. It scans a rock once: the sensor must see the floor again before the next scan |
| No signal from the remote | Two falling beeps | Wheels stop and the hub light turns red; the sensor reactions stay active |

The rover only reacts when a sensor sees the same thing 3 times in a row (about 60 ms), so one wrong reading does not make it stop or turn.

Settings near the top of `rover_rx.py`:
- `THROTTLE_SIGN`, `TURN_SIGN`: change to `-1` if a control feels inverted.
- `GAIN`, `MAX_SPEED`, `DEADZONE`: how strongly the rover responds to the levers. With `GAIN` 12 the rover reaches full speed at about a third of the lever's travel. `MAX_SPEED` is 400 because the rear motors turn 2.5 times faster than their wheels: above that they cannot keep up with the front wheels.
- `OBSTACLE_MM`, `BACKUP_SPEED`, `BACKUP_MS`, `TURN_SPEED`, `TURN_MS`: when, how fast and how far it avoids obstacles.
- `ROCK_COLORS`, `SCAN_TIME_MS`: which colors count as rocks and the shortest time a scan takes.
- `ROCK_MESSAGE`, `TEXT_ON`, `TEXT_OFF`: the message scrolled at a rock and how fast it scrolls. The scan lasts as long as the message.
- `CONFIRM_READS`: how many readings in a row a sensor needs before the rover reacts.
- `SOUND_VOLUME` (0 to 100) and the `SOUND_...` lines: the volume and the notes of each sound, as (frequency in Hz, length in ms).

## Status

`rover_rx.py` and `remote_tx.py` work on the robot with current Pybricks firmware (December 2026). They were also checked with a simulation of the Pybricks commands, with both the Pybricks 4 radio (`BLERadio`) and the older one, including single wrong sensor readings.

## Sources

| Source | Used for |
| --- | --- |
| [Exploration Rover](https://pybricks.com/projects/sets/mindstorms-robot-inventor/fan-inventions/exploration-rover/), Pybricks | Motor directions, gearing, rock scan and floor calibration |
| [StarterBot with a wireless lever remote](../../StarterBot/README.md) | The remote and the arcade driving |
| [Remote controlling LEGO Technic Mars Rover Perseverance](https://www.antonsmindstorms.com/2023/11/16/remote-controlling-lego-technic-mars-rover-perseverance-with-mindstorms-robot-inventor/), Anton's Mindstorms | Basis for the lever remote: self-centering motors, dead zone and speed scaling |
| [Messaging documentation](https://docs.pybricks.com/en/latest/messaging/index.html), Pybricks | `BLERadio`, used for hub-to-hub messages in Pybricks 4 |
| [Hub to hub communication using data broadcasting](https://pybricks.com/projects/tutorials/wireless/hub-to-hub/broadcast/), Pybricks | The older broadcast commands |

The motor setup, gearing, rock scan and floor calibration in `rover_rx.py` come from Pybricks' Exploration Rover program, © The Pybricks Authors, MIT License ([LICENSE_Pybricks.txt](../Autonomous/LICENSE_Pybricks.txt)).
