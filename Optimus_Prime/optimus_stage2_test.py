# Optimus Prime, stage 2: test of the truck base
# Runs on Optimus's hub with Pybricks.
#
# Ports:  A = right wheel   B = left wheel   E = stand-up motor
# (right and left as if you were sitting in the truck)
#
# START WITH THE RED BODY LYING FLAT on the truck bed.
# RIGHT button: driving test (as a truck, or slowly when standing).
# LEFT button:  stand up, or lie down again.
# The center button ends the program.

from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor
from pybricks.parameters import Port, Button, Direction, Color
from pybricks.robotics import DriveBase
from pybricks.tools import wait

# Tested on the robot in stage 1: COUNTERCLOCKWISE goes up.
LIFT_DIRECTION = Direction.COUNTERCLOCKWISE

LIFT_SPEED = 400   # motor speed in degrees per second
GEAR_RATIO = 24    # worm gear and 24-tooth gear
STANDING = 90      # angle of the body when it stands, in degrees

hub = PrimeHub()
right = Motor(Port.A, Direction.CLOCKWISE)
left = Motor(Port.B, Direction.COUNTERCLOCKWISE)
lift = Motor(Port.E, LIFT_DIRECTION)
lift.reset_angle(0)

# 56 mm wheels, 96 mm apart.
base = DriveBase(left, right, wheel_diameter=56, axle_track=96)


def move_body(target):
    """Turn the body to the target angle. Returns False if it was blocked."""
    hub.light.on(Color.YELLOW)
    goal = target * GEAR_RATIO
    going_up = goal > lift.angle()
    lift.run(LIFT_SPEED if going_up else -LIFT_SPEED)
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
    hub.light.on(Color.GREEN if target else Color.BLUE)
    return True


def wait_for_release():
    while hub.buttons.pressed():
        wait(10)


standing = False
hub.light.on(Color.BLUE)

while True:
    pressed = hub.buttons.pressed()

    if Button.LEFT in pressed:
        wait_for_release()
        if move_body(0 if standing else STANDING):
            standing = not standing

    elif Button.RIGHT in pressed:
        wait_for_release()
        if standing:
            # The robot's chest faces the back of the truck,
            # so the robot walks forward when the truck drives backward.
            base.settings(straight_speed=80, straight_acceleration=100,
                          turn_rate=60, turn_acceleration=100)
            base.straight(-200)
            base.turn(90)
            base.turn(-90)
            base.straight(200)
        else:
            base.settings(straight_speed=200, straight_acceleration=300,
                          turn_rate=120, turn_acceleration=300)
            base.straight(300)
            base.turn(90)
            base.turn(-90)
            base.straight(-300)
        base.stop()

    wait(10)
