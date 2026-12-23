# Mars Exploration Rover (MINDSTORMS Robot Inventor)

A six-wheeled rover built only with parts from the LEGO MINDSTORMS Robot Inventor set (51515). It drives around, avoids obstacles, and looks for colored "Mars rocks" with its color sensor.

## The mission

The rover plays a small version of NASA's Perseverance mission: explore the ground and find interesting rocks to study. Its two sensors are named in the program after Perseverance's instruments:
- **Mastcam** (the distance sensor) looks ahead for obstacles.
- **SHERLOC** (the color sensor) looks down at the ground for rocks. On Perseverance, SHERLOC is on the robotic arm and studies rocks up close.

Put a few red or cyan objects on the floor to act as rocks, then start the program. The rover:

1. **Learns the ground.** It measures the floor color first, so the floor itself is never taken for a rock.
2. **Explores.** It drives straight ahead, showing a beating heart on the hub.
3. **Finds a rock.** When the color sensor sees red or cyan, the rover stops and swings its scan arm over the rock for 5 seconds. It beeps and shows a circle while it sees the rock color.
4. **Avoids obstacles.** After a rock, or when something is closer than 50 cm, it backs up, turns, and explores in a new direction.

It keeps exploring until you stop the program. The SPIKE App version adds an ending: when it finds the red ball, it celebrates with a tune and the message "I've found a rock!", and its mission is over.

The model is the **Exploration Rover**, one of the Robot Inventor "Official Fan Inventions". Pybricks publishes its building instructions and program: [Exploration Rover - Pybricks](https://pybricks.com/projects/sets/mindstorms-robot-inventor/fan-inventions/exploration-rover/).

## Contents

| Folder or file | What it is |
| --- | --- |
| [Autonomous/](Autonomous/README.md) | The rover drives on its own: `Pybricks_Rover.py` for Pybricks, and `Spike_Rover.py` / `Spike_Rover.llsp3` for the LEGO SPIKE App |
| [Remote/](Remote/README.md) | You drive the rover with a second hub used as a lever remote: building instructions for the remote, the remote's program and two rover programs (arcade or tank driving), all for Pybricks. *Still being tested: not on GitHub yet* |
| [exploration-rover.pdf](https://pybricks.com/projects/sets/mindstorms-robot-inventor/fan-inventions/exploration-rover/exploration-rover.pdf) | Building instructions for the rover (157 pages), on the Pybricks website |
| [Build your Mars exploration rover (PDF)](https://esamultimedia.esa.int/docs/edu/T01_EN_Build_your_Mars_exploration_rover.pdf) | Background reading: ESA's classroom activity about LEGO Mars rovers, on the ESA website (see Sources) |

## Which program to use

| Program | Folder | Platform | Remote? |
| --- | --- | --- | --- |
| `Pybricks_Rover.py` | Autonomous | Pybricks | No |
| `Spike_Rover.py` / `Spike_Rover.llsp3` | Autonomous | LEGO SPIKE App | No |
| `Mars_Rover_Remote.py` + `remote_tx.py` | Remote | Pybricks | Yes, arcade driving like the [StarterBot](../StarterBot/README.md) |
| `rover_rx.py` + `remote_tx.py` | Remote | Pybricks | Yes, tank driving |

## Ports

| Port | Part |
| --- | --- |
| A | Color sensor (looks at the floor for rocks) |
| B | Distance sensor |
| C | Left front wheel (also swings the scan arm) |
| D | Right front wheel |
| E | Left rear wheels |
| F | Right rear wheels |

The rear motors drive their wheels through gears (8 > 24 > 12 > 20 teeth, overall 2.5 : 1). The programs account for this, so all wheels roll at the same speed.

## Switching firmware

The Pybricks programs and `Spike_Rover.py` need different firmware on the hub. A hub runs one firmware at a time.

| You want to run | App | Firmware on the hub |
| --- | --- | --- |
| `Pybricks_Rover.py`, `Mars_Rover_Remote.py`, `rover_rx.py`, `remote_tx.py` | [Pybricks Code](https://code.pybricks.com) | Pybricks |
| `Spike_Rover.py` / `Spike_Rover.llsp3` | SPIKE App 3 | LEGO |

- **To use Pybricks:** follow [Installing Pybricks](https://pybricks.com/learn/getting-started/install-pybricks/).
- **To go back to the SPIKE App:** see [If the SPIKE app does not recognize the hub](../../Spike/Rubik_Solver/README.md#if-the-spike-app-does-not-recognize-the-hub). Connect the hub to the SPIKE App by USB the first time and accept the update it offers. After that, Bluetooth works too.

**The SPIKE App or the MINDSTORMS app keeps disconnecting from the hub over Bluetooth?** The hub still has Pybricks firmware. LEGO's apps cannot work with it: they may find the hub, but the connection drops straight away. Use Pybricks Code instead, or restore the LEGO firmware as described above.

**The SPIKE App finds the hub's name over Bluetooth but keeps trying to update it?** The hub does not have SPIKE App 3 firmware yet (it has Pybricks or the older MINDSTORMS firmware), and the SPIKE App can only update a hub over USB. Connect the hub with a USB cable, accept the update and wait until the hub restarts; Bluetooth then works. The update removes Pybricks.

**The rover runs a program without the computer?** That is normal with Pybricks: the hub keeps the last program run from Pybricks Code, and pressing the center button starts it again. To change it, connect in Pybricks Code and run another program.

## Sources

| Source | Used for |
| --- | --- |
| [Exploration Rover](https://pybricks.com/projects/sets/mindstorms-robot-inventor/fan-inventions/exploration-rover/), Pybricks | The model, the building instructions and the original program |
| [pybricks-projects: exploration-rover](https://github.com/pybricks/pybricks-projects/tree/master/sets/mindstorms-robot-inventor/fan-inventions/exploration-rover), Pybricks on GitHub | Source of `Pybricks_Rover.py`, and the basis of the other programs |
| [Build your Mars exploration rover, Teach with space T01](https://esa.int/Education/Teachers_Corner/Build_your_Mars_exploration_rover_Teach_with_space_T01), European Space Agency | Background: an ESA classroom activity about building and programming a LEGO Mars rover. It uses LEGO MINDSTORMS EV3, not this set |
| [Installing Pybricks](https://pybricks.com/learn/getting-started/install-pybricks/) and [Pybricks documentation](https://docs.pybricks.com/en/latest/) | Pybricks firmware and commands |
| [SPIKE App 3 Python reference](https://spike.legoeducation.com/prime/help/lls-help-python), LEGO Education | The commands used by `Spike_Rover.py` |

The subfolder READMEs list the sources for their own programs.

`Autonomous/Pybricks_Rover.py` is © The Pybricks Authors, MIT License ([LICENSE_Pybricks.txt](Autonomous/LICENSE_Pybricks.txt)), with two commands updated. The building instructions and the ESA activity are linked rather than copied.

LEGO® and MINDSTORMS® are trademarks of the LEGO Group, which does not sponsor, authorize or endorse this project.
