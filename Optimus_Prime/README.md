# Optimus Prime

Our own design: a truck that stands up by motor and becomes a robot that rolls on its feet. Driven with a two-lever remote.

An original fan design, built from the MINDSTORMS Robot Inventor (51515) and SPIKE Prime (45678) sets together, and programmed with [Pybricks](https://pybricks.com/). Build the stages in order; each one has its own instructions and test.

## Stages

| Stage | What | Status |
| --- | --- | --- |
| 1 | The mechanism that stands him up | Built and tested |
| 2 | Truck base: two drive motors, wheels and hub | Built and tested: runs OK |
| 3 | Two independent arms, each with its own motor | Built and tested: all tests work |
| 4 | Chest, head and smokestacks | Built and tested: all tests work |
| 5 | The two-lever remote and the driving programs | Built and running: he is driven with the remote, and the arms work |

## Stage 1 files

| File | What it is |
| --- | --- |
| `optimus_stage1_instructions.pdf` | Building instructions: 43 pieces, 8 steps, and the test |
| `optimus_stage1.io` | BrickLink Studio model |
| `optimus_stage1_test.py` | Pybricks test program: hold right to stand up, left to lie down (motor in port E) |
| `optimus_stage1_auto.py` | The same test without buttons: beeps, stands up, waits and lies down (first run: only 15 degrees) |

The motor turns a worm gear, which turns a 24-tooth gear on the axle of the body: 24 motor turns make one turn of the body, so standing up takes 6 motor turns. A worm gear can't be turned from the other side, so he should stay standing with the motor off.

**Pieces for stage 1:** the large motor (54675) is from SPIKE Prime (45678) and the worm gear is in neither set. The Robot Inventor set (51515) has all the others. The design uses the 2-stud worm gear, part 4716 or 32905. Set contents are from [Rebrickable](https://rebrickable.com/downloads/).

## Stage 2 files

| File | What it is |
| --- | --- |
| `optimus_stage2_instructions.pdf` | Building instructions: 50 more pieces, 8 steps, cables and the test |
| `optimus_stage2.io` | BrickLink Studio model of stages 1 and 2 together |
| `optimus_stage2_test.py` | Pybricks test program: right button drives, left button stands up or lies down |
| `optimus_stage2_auto.py` | The same test without buttons, in four parts: set `TEST` to 1, 2, 3 or 4 |

| Port | Motor |
| --- | --- |
| A | Right wheel |
| B | Left wheel |
| E | Stand-up motor |

**Pieces for stage 2:** all from the Robot Inventor set (51515), except the caster holder (39370) and its 19 mm ball (52629), which come with SPIKE Prime (45678).

## Stage 3 files

| File | What it is |
| --- | --- |
| `optimus_stage3_instructions.pdf` | Building instructions: 32 more pieces, 4 steps, cables and the test |
| `optimus_stage3.io` | BrickLink Studio model of stages 1 to 3 together |
| `optimus_stage3_auto.py` | Pybricks test program without buttons, in parts: set `TEST` to 0 (stand up and lie down again), 5 (stand up and stay), 1 and 2 (arms), 4 (lie down) or 3 (everything) |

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
| `optimus_stage4_instructions.pdf` | Building instructions: 63 more pieces, 5 steps, the test and optional red and blue pieces |
| `optimus_stage4.io` | BrickLink Studio model of the complete robot |

No new motors, ports or programs: test it with `optimus_stage3_auto.py` and `optimus_stage2_auto.py`. All pieces are in the Robot Inventor set (51515).

## Stage 5 files

| File | What it is |
| --- | --- |
| `optimus_stage5_instructions.pdf` | Building the remote (45 pieces, 11 steps), loading the programs with Pybricks, driving, transforming, arms and body, and the first test |
| `optimus_remote.io` | BrickLink Studio model of the remote |
| `optimus_stage5_robot.py` | Pybricks program for Optimus's hub |
| `optimus_stage5_remote.py` | Pybricks program for the remote's hub |

| Remote | As a truck | As a robot |
| --- | --- | --- |
| Left and right lever | Wheels, or the body up and down | Wheels, arms, or the body up and down |
| Arrow on your left (next to port F) | Become a robot | - |
| Arrow on your right (next to port E) | - | Become a truck |
| Small Bluetooth button | Switch the levers: drive, body | Switch the levers: drive, arms, body |

The arrows on Optimus's own hub do the same as those on the remote, also when the remote is off.

Optimus uses radio channel 5, so other robots don't react to it. Always start him lying flat, and transform him back into a truck before stopping the program.

## Program your own moves

`optimus_body_moves.py` moves the body up and down without the remote: list the angles at the end of the program (0 = flat, 90 = standing). Set `START` to where the body is before you run it.

## Sources

- [Pybricks](https://pybricks.com/) firmware and [its documentation](https://docs.pybricks.com/); the programs are loaded with [Pybricks Code](https://code.pybricks.com/)
- The two-lever remote is based on Anton's Mindstorms: [Remote controlling the LEGO Technic Mars Rover Perseverance](https://www.antonsmindstorms.com/2023/11/16/remote-controlling-lego-technic-mars-rover-perseverance-with-mindstorms-robot-inventor/)
- Set contents: [Rebrickable](https://rebrickable.com/downloads/)
- Studio models: [BrickLink Studio](https://www.bricklink.com/v3/studio/download.page), with parts from the [LDraw](https://www.ldraw.org/) library

TRANSFORMERS and OPTIMUS PRIME are trademarks of Hasbro, and LEGO® is a trademark of the LEGO Group. Neither company sponsors, authorizes or endorses this project.
