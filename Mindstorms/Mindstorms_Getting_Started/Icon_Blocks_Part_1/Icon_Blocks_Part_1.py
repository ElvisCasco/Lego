# Icon Blocks - Part 1 (Light and Sound) - LEGO MINDSTORMS Robot Inventor
# "Getting Started" lesson, rewritten for the LEGO SPIKE App 3 (Python).
# Original mission: "Getting Started - Icon Blocks - Part 1".
#
# Icon blocks:  when program starts
#               show image on the light matrix (a smiley)
#               play hub sound effect 1
# Press the hub's center button to stop.

from hub import light_matrix, sound
import runloop

# The icon block's image: 25 brightness digits 0-9, row by row (top row first).
IMAGE = "9909999099000009000909990"
# 99099
# 99099
# 00000
# 90009
# 09990

SOUND_VOLUME = 80
# Hub beeps that stand in for Robot Inventor sound effect 1: (frequency Hz, ms).
EFFECT_1 = [(659, 90), (880, 90), (1319, 160)]


def show_icon_image(digits):
    # Icon block brightness 0-9 -> SPIKE 3 brightness 0-100.
    light_matrix.show([int(d) * 100 // 9 for d in digits])


async def play_beeps(notes):
    for freq, ms in notes:
        await sound.beep(freq, ms, SOUND_VOLUME)


async def main():
    show_icon_image(IMAGE)
    await play_beeps(EFFECT_1)
    # Keep the program (and the image) on until STOP, as in the Robot Inventor app.
    while True:
        await runloop.sleep_ms(1000)

runloop.run(main())
