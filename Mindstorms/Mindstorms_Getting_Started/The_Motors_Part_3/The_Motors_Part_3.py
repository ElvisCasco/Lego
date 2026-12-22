# The Motors - Part 3 - LEGO MINDSTORMS Robot Inventor "Getting Started" lesson,
# rewritten for the LEGO SPIKE App 3 (Python).
# Original mission: "Getting Started - The Motors - Part 3" (More Motor Controls).
#
# Blocks:  when program starts
#          run motor [A] clockwise for 1 rotations

from hub import port
import motor
import runloop

MOTOR = port.A
ROTATIONS = 1           # change this to make the motor turn that many times

# Robot Inventor motor blocks run at 75 % unless a speed is set.
MOTOR_SPEED_PCT = 75


def speed(pct):
    # Block speed in % -> motor velocity in degrees per second.
    return int(max(-1100, min(1100, pct * 11)))


async def main():
    # Clockwise = positive velocity in SPIKE 3. Waits until the turn is done.
    await motor.run_for_degrees(MOTOR, int(ROTATIONS * 360), speed(MOTOR_SPEED_PCT))

runloop.run(main())
