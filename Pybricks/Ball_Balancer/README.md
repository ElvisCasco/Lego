# Ball balancer (MINDSTORMS Robot Inventor + Pybricks)

A robot that balances on top of a ball, built only with parts from the LEGO MINDSTORMS Robot Inventor set (51515).
It is the Pybricks project [Building a LEGO MINDSTORMS Robot that balances on a ball](https://pybricks.com/project/lego-mindstorms-ball-balancer/) by Laurens Valk.

The robot rides on the set's ball with two motors and small wheels. The hub's gyro measures the tilt many times a second, and the motors drive the ball to keep the robot upright.

**Building instructions:** [ball-balancer-mindstorms-robot-inventor.pdf](https://pybricks.com/project/mindstorms-robot-inventor/balancer/ball-balancer-mindstorms-robot-inventor.pdf) (16 pages, on the Pybricks website).

## The files

Everything for this robot comes from Pybricks, so this folder only describes it. Get the files from Pybricks:

| File | What it is |
| --- | --- |
| [ball_balancer_blocks.py](https://pybricks.com/assets/programs/ball_balancer_blocks.py) | The program as a Pybricks **block** program. Open it in Pybricks Code to see and edit the blocks. |
| Python version | The same program as plain **Pybricks Python**, on the [project page](https://pybricks.com/project/lego-mindstorms-ball-balancer/) under "Running it as a Python program". |
| [Building instructions (PDF)](https://pybricks.com/project/mindstorms-robot-inventor/balancer/ball-balancer-mindstorms-robot-inventor.pdf) | How to build the robot |

## Building notes

- **Page 2, step 5:** the small teal ball and the teal tube that slide onto the red axle under the frame are not necessary. When we built the robot, it worked without them, so you can leave them out.

## What you need

- The LEGO MINDSTORMS Robot Inventor set (51515): hub, two motors, the small wheels and the ball.
- The hub with **Pybricks firmware**. This program does not run in the LEGO SPIKE or MINDSTORMS apps. The LEGO apps are too slow for this kind of balancing, so the project uses Pybricks.

| Port | Part |
| --- | --- |
| B | Motor that balances the X axis |
| F | Motor that balances the Y axis |

The hub is mounted at an angle, so the program tells Pybricks how it sits: `top_side=vector(1, 1, 0)`, `front_side=vector(-1, 1, 0)`.

## How to run it

1. Install Pybricks on the hub: open [code.pybricks.com](https://code.pybricks.com) in Chrome or Edge, and follow [Installing Pybricks](https://pybricks.com/learn/getting-started/install-pybricks/).
2. Open the program in either form:
   - **Blocks:** open it straight in Pybricks Code with [this link](https://code.pybricks.com/?open=learn/ball_balancer_blocks), or download [ball_balancer_blocks.py](https://pybricks.com/assets/programs/ball_balancer_blocks.py) and import it.
   - **Python:** create a new Python program and paste in the code from the [project page](https://pybricks.com/project/lego-mindstorms-ball-balancer/) ("Running it as a Python program").
3. **Let the gyro calibrate first:** after turning the hub on, leave the robot lying still on the desk or floor for a few seconds.
4. Put the robot on top of the ball and hold it upright between your hands, keep it still, and press **Run**.
   - The program first checks that the gyro is ready. If the hub beeps once and stops, the gyro wasn't ready: hold the robot still and run it again.
   - The position at start counts as "upright", so start with the robot level.
5. Carefully let go. Keep your hands close in case it falls, but don't push it: it needs to find its balance by itself. It keeps balancing until you stop the program.

To use the hub with the LEGO SPIKE App again afterwards, restore the LEGO firmware. The steps are in [If the SPIKE app does not recognize the hub](../../Spike/Rubik_Solver/README.md#if-the-spike-app-does-not-recognize-the-hub).

## How it works

The `balance` function runs for each axis every 10 ms. It adds up four measurements, each with its own weight:
- the tilt angle of the hub (relative to the start),
- how fast the hub is tilting (gyro angular velocity),
- the motor's angle,
- the motor's speed.

The result goes to the motor as power. Two adjustments make it work reliably:
- **Friction:** an extra 10 % in the same direction overcomes friction.
- **Battery:** the power is scaled by the battery voltage, so the robot behaves the same as the battery runs down.

The weights (88, 0.35, 0.72, 0.19) are the values from the Pybricks project.

## Sources

| Source | Used for |
| --- | --- |
| [Building a LEGO MINDSTORMS Robot that balances on a ball](https://pybricks.com/project/lego-mindstorms-ball-balancer/), Laurens Valk, Pybricks | The robot, the program and its explanation |
| [Building instructions (PDF)](https://pybricks.com/project/mindstorms-robot-inventor/balancer/ball-balancer-mindstorms-robot-inventor.pdf), Pybricks | Building the robot |
| [ball_balancer_blocks.py](https://pybricks.com/assets/programs/ball_balancer_blocks.py), Pybricks | The block program |
| [Installing Pybricks](https://pybricks.com/learn/getting-started/install-pybricks/), Pybricks | Putting Pybricks on the hub |
| [Pybricks documentation](https://docs.pybricks.com/en/latest/) | The `InventorHub`, `Motor` and IMU functions used by the program |

A SPIKE Prime version of the same robot is also on the Pybricks site: [LEGO SPIKE ball balancer](https://pybricks.com/project/lego-spike-ball-balancer/).

LEGO® and MINDSTORMS® are trademarks of the LEGO Group, which does not sponsor, authorize or endorse this project.
