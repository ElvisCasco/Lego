# The Hub - Part 3 - LEGO MINDSTORMS Robot Inventor "Getting Started" lesson,
# rewritten for the LEGO SPIKE App 3 (Python).
# Original program: "Getting Started - The Hub - Part 3" (its blocks are the same as Part 1).
#
# Only the hub is used: nothing needs to be connected to ports A-F.

from hub import light_matrix, sound
import runloop

# Image from the original, digits 0-9 of '9909999099000009000909990' scaled to 0-100 (a smiley).
SMILEY = [100, 100, 0, 100, 100,
          100, 100, 0, 100, 100,
          0, 0, 0, 0, 0,
          100, 0, 0, 0, 100,
          0, 100, 100, 100, 0]

# "start playing beep 60": MIDI note 60 = middle C, about 262 Hz.
BEEP_HZ = 262
BEEP_VOLUME = 100
# The Robot Inventor block starts a tone that does not stop by itself. The hub
# can only beep for a set time, so the tone is repeated until the program is
# stopped. Set KEEP_BEEPING = False for a single 1-second beep instead.
KEEP_BEEPING = True


async def main():
    light_matrix.show(SMILEY)
    await sound.beep(BEEP_HZ, 1000, BEEP_VOLUME)
    while KEEP_BEEPING:
        await sound.beep(BEEP_HZ, 1000, BEEP_VOLUME)


runloop.run(main())
