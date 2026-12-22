# The Motors - Part 2 - LEGO MINDSTORMS Robot Inventor "Getting Started" lesson,
# rewritten for the LEGO SPIKE App 3 (Python).
# Original mission: "Getting Started - The Motors - Part 2" (Motor Speed).
#
# Blocks:  when program starts
#          set speed of motor [A] to 75 %
#          start motor [A] clockwise
# Try other speeds between -100 and 100 (negative = the other direction).
# Press the hub's center button to stop.

from hub import port
import motor
import runloop

MOTOR = port.A
MOTOR_SPEED_PCT = 75    # "set speed to 75 %"; any value from -100 to 100


def speed(pct):
    # Block speed in % -> motor velocity in degrees per second.
    return int(max(-1100, min(1100, pct * 11)))


async def main():
    # "start motor clockwise" at the set speed; it keeps running until STOP.
    motor.run(MOTOR, speed(MOTOR_SPEED_PCT))
    while True:
        await runloop.sleep_ms(1000)

runloop.run(main())
