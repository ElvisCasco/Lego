# Optimus Prime, stage 1: automatic test, no buttons needed
# Runs on the robot's hub with Pybricks. Motor in port E.
#
# START WITH THE RED BODY LYING FLAT.
# The program beeps 3 times, stands the body up, waits, and lies it down again.
# To stop early, press the center button or Stop in Pybricks Code.

from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor
from pybricks.parameters import Port, Direction, Color
from pybricks.tools import wait

# FIRST RUN: leave ANGLE at 15 and check that the body goes UP.
# If it goes up:   change ANGLE to 90 to stand up fully.
# (LIFT_DIRECTION was tested on the robot: COUNTERCLOCKWISE goes up.)
ANGLE = 15
LIFT_DIRECTION = Direction.COUNTERCLOCKWISE

REPEATS = 1        # how many times to stand up and lie down
WAIT_UP = 3000     # time standing, in milliseconds
SPEED = 400        # motor speed in degrees per second
GEAR_RATIO = 24    # worm gear and 24-tooth gear

hub = PrimeHub()
lift = Motor(Port.E, LIFT_DIRECTION)
lift.reset_angle(0)


def move_body(target):
    """Turn the body to the target angle. Returns False if it was blocked."""
    goal = target * GEAR_RATIO
    going_up = goal > lift.angle()
    hub.light.on(Color.YELLOW)
    lift.run(SPEED if going_up else -SPEED)
    time = 0
    while (lift.angle() < goal) if going_up else (lift.angle() > goal):
        if time > 500 and lift.stalled():
            lift.stop()
            hub.light.on(Color.RED)
            print("Blocked at", round(lift.angle() / GEAR_RATIO), "degrees")
            return False
        wait(10)
        time += 10
    lift.brake()
    hub.light.on(Color.GREEN)
    print("Body angle:", round(lift.angle() / GEAR_RATIO), "degrees")
    return True


for number in range(3):
    hub.speaker.beep()
    wait(700)

for number in range(REPEATS):
    print("Round", number + 1)
    if not move_body(ANGLE):
        break
    wait(WAIT_UP)
    if not move_body(0):
        break
    wait(1000)

wait(1000)
