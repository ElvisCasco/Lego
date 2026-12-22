# The Motors - Part 1 - LEGO MINDSTORMS Robot Inventor "Getting Started" lesson,
# rewritten for the LEGO SPIKE App 3 (Python).
# Original mission: "Getting Started - The Motors - Part 1".
#
# Blocks:  when program starts
#          start motor [A] clockwise
# The lesson then asks you to select all four motors (A, B, C, D) in the dropdown,
# so this program starts every motor that is connected to ports A-D.
# Press the hub's center button to stop.

from hub import port
import motor
import runloop

# "All four motors": every port is tried and ports with no motor are skipped,
# so the motors can be on any ports. Use [port.A] for the first half of the lesson.
MOTOR_PORTS = [port.A, port.B, port.C, port.D, port.E, port.F]

# Robot Inventor motor blocks run at 75 % unless a speed is set.
MOTOR_SPEED_PCT = 75


def speed(pct):
    # Block speed in % -> motor velocity in degrees per second.
    return int(max(-1100, min(1100, pct * 11)))


def start_motor(p, pct):
    # "start motor clockwise": keep running until the program stops.
    # Ports with nothing connected are skipped.
    try:
        motor.run(p, speed(pct))
    except Exception:
        pass


async def main():
    for p in MOTOR_PORTS:
        start_motor(p, MOTOR_SPEED_PCT)
    # The block program keeps running (and the motors turning) until STOP.
    while True:
        await runloop.sleep_ms(1000)

runloop.run(main())
