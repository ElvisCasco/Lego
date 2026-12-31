# Optimus Prime

Our own design: a truck that stands up by motor and becomes a robot that rolls on its feet. Driven with a two-lever remote.

An original fan design, built from the MINDSTORMS Robot Inventor (51515) and SPIKE Prime (45678) sets together, and programmed with [Pybricks](https://pybricks.com/). Build the stages in order; each one has its own instructions and test.

## Folders

| Folder | What is in it |
| --- | --- |
| [`pdf`](pdf/) | Building instructions of the five stages |
| [`building`](building/) | BrickLink Studio models (`.io`) of the robot and the remote |
| [`programs`](programs/) | Pybricks programs (`.py`) for the tests, the remote control and the Basic Mission |

## Stages

| Stage | What | Status |
| --- | --- | --- |
| 1 | The mechanism that stands him up | Built and tested |
| 2 | Truck base: two drive motors, wheels and hub | Built and tested: runs OK |
| 3 | Two independent arms, each with its own motor | Built and tested: all tests work |
| 4 | Chest, head and smokestacks | Built and tested: all tests work |
| 5 | The two-lever remote, the driving programs and a distance sensor | Built and tested: runs with the remote, and the Basic Mission works |

## Stage 1 files

| File | What it is |
| --- | --- |
| [`optimus_stage1_instructions.pdf`](pdf/optimus_stage1_instructions.pdf) | Building instructions: 43 pieces, 8 steps, and the test |
| [`optimus_stage1.io`](building/optimus_stage1.io) | BrickLink Studio model |
| [`optimus_stage1_test.py`](programs/optimus_stage1_test.py) | Pybricks test program: hold right to stand up, left to lie down (motor in port E) |
| [`optimus_stage1_auto.py`](programs/optimus_stage1_auto.py) | The same test without buttons: beeps, stands up, waits and lies down (first run: only 15 degrees) |

The motor turns a worm gear, which turns a 24-tooth gear on the axle of the body: 24 motor turns make one turn of the body, so standing up takes 6 motor turns. A worm gear can't be turned from the other side, so he should stay standing with the motor off.

**Pieces for stage 1:** the large motor (54675) is from SPIKE Prime (45678) and the worm gear is in neither set. The Robot Inventor set (51515) has all the others. The design uses the 2-stud worm gear, part 4716 or 32905. Set contents are from [Rebrickable](https://rebrickable.com/downloads/).

## Stage 2 files

| File | What it is |
| --- | --- |
| [`optimus_stage2_instructions.pdf`](pdf/optimus_stage2_instructions.pdf) | Building instructions: 50 more pieces, 8 steps, cables and the test |
| [`optimus_stage2.io`](building/optimus_stage2.io) | BrickLink Studio model of stages 1 and 2 together |
| [`optimus_stage2_test.py`](programs/optimus_stage2_test.py) | Pybricks test program: right button drives, left button stands up or lies down |
| [`optimus_stage2_auto.py`](programs/optimus_stage2_auto.py) | The same test without buttons, in four parts: set `TEST` to 1, 2, 3 or 4 |

| Port | Motor |
| --- | --- |
| A | Right wheel |
| B | Left wheel |
| E | Stand-up motor |

**Pieces for stage 2:** all from the Robot Inventor set (51515), except the caster holder (39370) and its 19 mm ball (52629), which come with SPIKE Prime (45678).

## Stage 3 files

| File | What it is |
| --- | --- |
| [`optimus_stage3_instructions.pdf`](pdf/optimus_stage3_instructions.pdf) | Building instructions: 32 more pieces, 4 steps, cables and the test |
| [`optimus_stage3.io`](building/optimus_stage3.io) | BrickLink Studio model of stages 1 to 3 together |
| [`optimus_stage3_auto.py`](programs/optimus_stage3_auto.py) | Pybricks test program without buttons, in parts: set `TEST` to 0 (stand up and lie down again), 5 (stand up and stay), 1 and 2 (arms), 4 (lie down) or 3 (everything) |

| Port | Motor |
| --- | --- |
| D | His right arm |
| C | His left arm |

The arms only move when he is standing: in truck mode, moving them forward would push them into the floor.

**Motors:** all seven motors of the two sets are used.

| Motors | From | Used for |
| --- | --- | --- |
| 1 large | SPIKE Prime (45678) | Standing up (port E) |
| 4 medium | Robot Inventor (51515) | Two wheels (A, B) and two arms (D, C) |
| 2 medium | SPIKE Prime (45678) | The two levers of the remote |

All other pieces for stage 3 are in the Robot Inventor set.

## Stage 4 files

| File | What it is |
| --- | --- |
| [`optimus_stage4_instructions.pdf`](pdf/optimus_stage4_instructions.pdf) | Building instructions: 63 more pieces, 5 steps, the test and optional red and blue pieces |
| [`optimus_stage4.io`](building/optimus_stage4.io) | BrickLink Studio model of the complete robot |

No new motors, ports or programs: test it with [`optimus_stage3_auto.py`](programs/optimus_stage3_auto.py) and [`optimus_stage2_auto.py`](programs/optimus_stage2_auto.py). All pieces are in the Robot Inventor set (51515).

## Stage 5 files

| File | What it is |
| --- | --- |
| [`optimus_stage5_instructions.pdf`](pdf/optimus_stage5_instructions.pdf) | Building the remote (45 pieces, 11 steps), loading the programs with Pybricks, driving, transforming, arms and body, the first test, the Basic Mission, and the question mark on his hub |
| [`optimus_stage5.io`](building/optimus_stage5.io) | BrickLink Studio model of the complete robot with the distance sensor |
| [`optimus_remote.io`](building/optimus_remote.io) | BrickLink Studio model of the remote |
| [`optimus_stage5_robot.py`](programs/optimus_stage5_robot.py) | Pybricks program for Optimus's hub |
| [`optimus_stage5_remote.py`](programs/optimus_stage5_remote.py) | Pybricks program for the remote's hub |
| [`final_stage_auto.py`](programs/final_stage_auto.py) | Basic Mission: a show without the remote |

| Remote | As a truck | As a robot |
| --- | --- | --- |
| Left and right lever | Wheels, or the body up and down | Wheels, arms, or the body up and down |
| Arrow on your left (next to port F) | Become a robot | The levers move the body up and down |
| Arrow on your right (next to port E) | - | Become a truck |
| Small Bluetooth button | Switch the levers between wheels and body | **Switch the levers between wheels and arms** |

### Moving the arms, step by step

1. Press the arrow next to F on the remote. Wait until he stands: **green** light, the levers move the wheels.
2. Press the **small Bluetooth button** on the remote once: two beeps and a **magenta** light. Now the levers move the arms.
3. Let both levers rest in the middle for a moment.
4. Left lever forward: his left arm goes up. Pull it back: it goes down. The right lever does the same with his right arm. Let go and the arm stays where it is.
5. Press the small Bluetooth button once more: one beep, **green** light, and the levers move the wheels again. The arms stay where they are.

Each press switches between wheels and arms. As a truck the arms can't move, because they would hit the floor.

**Distance sensor:** it sits in front, under the frame of the hub, held by two 5-long beams and 6 black pins, with its cable in port F. While the levers move the wheels, he drives slowly when something is near and stops about 2 cm from it. Then he backs up 5 cm and turns right 90 degrees. The sensor can't measure well below about 5 cm, so he counts the last centimeters with his wheels. If he stands still, he reacts to something held about 4 cm in front of the sensor. The sensor looks where the cab points, so as a robot it looks behind him. It is optional: without it he drives as before.

The arrows on Optimus's own hub do the same as those on the remote, also when the remote is off.

Optimus uses radio channel 5, so other robots don't react to it. Start with his arms along the body.

The hub remembers whether his body is flat or standing, so the arrows never push him backward into the middle motor when he already stands.

### His hub shows a question mark

The **?** is not an error. [`optimus_stage5_robot.py`](programs/optimus_stage5_robot.py) doesn't know whether he lies flat or stands, so it asks you, and his body waits for your answer. Put his arms down along his body and press one arrow **on his own hub**, not on the remote:

| He is now | Press the arrow |
| --- | --- |
| Lying flat (truck) | Next to port E (`<`) |
| Standing straight up (robot) | Next to port F (`>`) |

- **What happens then:** the ? disappears and he beeps once. He doesn't move: this press only answers the question.
- **Choose carefully:** if you press E while he stands, he can be pushed backward into the middle motor.
- **Pressed the wrong one?** Stop with the round button, and start again while you hold the correct arrow, until you hear the beep.
- **He is halfway?** Neither answer is right. Stop the program, turn the stand-up motor by hand until he is flat, start again and press E.
- **When you see it:** normally only the first time. It can come back if you turn the stand-up motor by hand or update the Pybricks firmware.

## Basic Mission

[`final_stage_auto.py`](programs/final_stage_auto.py) is a show without the remote. It takes about 40 seconds:

1. As a truck, he drives a square of 25 cm: forward and turn, 4 times.
2. He transforms into a robot.
3. Right arm up and down.
4. Left arm up and down.
5. Both arms up and down at the same time.
6. He lies down again as a truck, ready for the next start.

**How to run it**

1. Put him on a flat floor with about 60 cm free on all sides.
2. Lay him flat, with his arms along the body.
3. Import [`final_stage_auto.py`](programs/final_stage_auto.py) in [Pybricks Code](https://code.pybricks.com/), connect to Optimus's hub and click Run.
4. He beeps 3 times and starts. Don't touch him while he beeps: the gyro needs him to be still. To stop early, press the round button on his hub.
5. To use the remote again, load [`optimus_stage5_robot.py`](programs/optimus_stage5_robot.py) again.

| Setting | Now | What it does |
| --- | --- | --- |
| `TURN` | `"right"` | `"left"` drives the square the other way round |
| `SIDE` | `250` | Side of the square in mm |
| `CORNER` | `90` | Degrees at each corner. The gyro in his hub measures the turn, and he corrects it by himself |
| `LIE_DOWN` | `True` | `False` leaves him standing at the end |

**Something in front of him:** while he drives the square, he brakes when the distance sensor sees something at 6 cm, and stops about 2 to 4 cm from it. The light turns orange, he backs up 5 cm and beeps twice. When you take the thing away, he finishes the square. The sensor can't measure well below about 5 cm, so he can't wait until exactly 2 cm.

A red light means that he stopped the show, because his body or an arm is blocked. Take away what blocks him, move his arms down by hand and start again. The pictures are on page 20 of [`optimus_stage5_instructions.pdf`](pdf/optimus_stage5_instructions.pdf).

## Program your own moves

[`optimus_body_moves.py`](programs/optimus_body_moves.py) moves the body up and down without the remote: list the angles at the end of the program (0 = flat, 90 = standing). The hub remembers where the body is; if it remembers wrong, set `START` to 0 (flat) or 90 (standing) once.

## Sources

- [Pybricks](https://pybricks.com/) firmware and [its documentation](https://docs.pybricks.com/); the programs are loaded with [Pybricks Code](https://code.pybricks.com/)
- The two-lever remote is based on Anton's Mindstorms: [Remote controlling the LEGO Technic Mars Rover Perseverance](https://www.antonsmindstorms.com/2023/11/16/remote-controlling-lego-technic-mars-rover-perseverance-with-mindstorms-robot-inventor/)
- Set contents: [Rebrickable](https://rebrickable.com/downloads/)
- Studio models: [BrickLink Studio](https://www.bricklink.com/v3/studio/download.page), with parts from the [LDraw](https://www.ldraw.org/) library

TRANSFORMERS and OPTIMUS PRIME are trademarks of Hasbro, and LEGO® is a trademark of the LEGO Group. Neither company sponsors, authorizes or endorses this project.
