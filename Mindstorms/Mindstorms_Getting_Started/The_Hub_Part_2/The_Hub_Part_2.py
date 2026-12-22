# The Hub - Part 2 - LEGO MINDSTORMS Robot Inventor "Getting Started" lesson,
# rewritten for the LEGO SPIKE App 3 (Python).
# Original program: "Getting Started - The Hub - Part 2".
#
# Only the hub is used: nothing needs to be connected to ports A-F.
# Turn the hub so that its front side faces up and it beeps.

from hub import sound, motion_sensor, light_matrix
import runloop

# "beep 60 for 0.2 seconds": MIDI note 60 = middle C, about 262 Hz.
BEEP_HZ = 262
BEEP_MS = 200
BEEP_VOLUME = 100
# Robot Inventor "front" -> SPIKE motion_sensor.FRONT (see README).
WANTED_FACE = motion_sensor.FRONT
# Not in the original lesson: a smiley at start shows the program is running,
# and every change of the up face is printed in the SPIKE App console, so you
# can see which side SPIKE calls "front". Set SHOW_HELP = False to remove both.
SHOW_HELP = True
FACE_NAMES = {motion_sensor.TOP: "TOP (light matrix up)", motion_sensor.FRONT: "FRONT",
              motion_sensor.RIGHT: "RIGHT", motion_sensor.BOTTOM: "BOTTOM",
              motion_sensor.LEFT: "LEFT", motion_sensor.BACK: "BACK"}


# when hub orientation is front: runs each time the front side turns up.
async def when_front_up():
    was_up = False
    last_face = None
    if SHOW_HELP:
        light_matrix.write("Hi")
        print("Running. Turn the hub: it beeps when FRONT faces up.")
    while True:
        face = motion_sensor.up_face()
        if SHOW_HELP and face != last_face:
            print("Up face:", FACE_NAMES.get(face, face))
        last_face = face
        is_up = face == WANTED_FACE
        if is_up and not was_up:
            await sound.beep(BEEP_HZ, BEEP_MS, BEEP_VOLUME)
        was_up = is_up
        await runloop.sleep_ms(50)


runloop.run(when_front_up())
