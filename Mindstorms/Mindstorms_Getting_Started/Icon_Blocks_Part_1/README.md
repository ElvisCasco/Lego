# Icon Blocks - Part 1 (Light and Sound)

Original mission: "Getting Started - Icon Blocks - Part 1" (Robot Inventor app, Getting Started activities, program slot 0).
No mission code is shown for this lesson. Brief: "Learn how to program with Icon Blocks, a simple and easy alternative for
creating quick programs."

No model and nothing on the ports needed: only the hub. When the program starts, the light matrix shows a smiley
and the hub plays a sound effect. Icon blocks are simplified blocks; here they are written as the same light-matrix
and sound commands in Python. Edit `IMAGE` to draw your own image (the lesson's last step).

## Ports

None.

## Open the ready-made project (`Icon_Blocks_Part_1.llsp3`)

1. Open the LEGO Education SPIKE App 3.
2. Use the app's **Open** command (in the desktop app: **File > Open**) and choose `Icon_Blocks_Part_1.llsp3` from this folder. It opens as a Python project that already holds the code of `Icon_Blocks_Part_1.py`.
3. Connect the hub (USB or Bluetooth), connect the parts listed in the ports table, pick a program slot and press **Run**. Press the hub center button or **Stop** to end.

If you prefer, the steps below do the same by pasting `Icon_Blocks_Part_1.py` into a new Python project.

## How to run it in the SPIKE app

1. Open the LEGO Education SPIKE App 3, start a new **Python** project for SPIKE Prime and connect the hub.
2. Replace the editor contents with the contents of `Icon_Blocks_Part_1.py` (or open the `.llsp3` file if there is one).
3. Connect the parts listed in the ports table and press **Run**. Press the hub center button or **Stop** to end.

## Differences from the original

- Icon block "show image": the 25 brightness digits 0-9 are scaled to 0-100 for `light_matrix.show`.
- Icon block "play effect hub sound 1": the Robot Inventor sound files are not on a SPIKE-firmware hub, so a short
  rising three-beep melody (about 0.35 s) replaces it.
- The program stays running (idle loop) so the image stays on the matrix until Stop; when a SPIKE 3 program ends,
  the hub returns to its own display.
