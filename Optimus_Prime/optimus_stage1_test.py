# Optimus Prime, stage 1: test of the stand-up mechanism
# Runs on the robot's hub with Pybricks. Motor in port E.
#
# START WITH THE RED BODY LYING FLAT: the program calls that position 0 degrees.
# Hold the RIGHT button: the body stands up.   Let go: it stops.
# Hold the LEFT button:  the body lies down.   Let go: it stops.
# The center button ends the program.

from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor
from pybricks.parameters import Port, Button, Direction, Color
from pybricks.tools import wait

# Tested on the robot: COUNTERCLOCKWISE makes the RIGHT button lift the body.
LIFT_DIRECTION = Direction.COUNTERCLOCKWISE

SPEED = 400        # motor speed in degrees per second
GEAR_RATIO = 24    # worm gear and 24-tooth gear: 24 motor turns = 1 turn
STANDING = 90      # angle of the body when it stands, in degrees

hub = PrimeHub()
lift = Motor(Port.E, LIFT_DIRECTION)
lift.reset_angle(0)

moving = 0
moving_time = 0

while True:
    pressed = hub.buttons.pressed()
    angle = lift.angle() / GEAR_RATIO

    wanted = 0
    if Button.RIGHT in pressed and angle < STANDING:
        wanted = 1
    elif Button.LEFT in pressed and angle > 0:
        wanted = -1

    if wanted != moving:
        moving = wanted
        moving_time = 0
        if moving == 0:
            lift.brake()
            print("Body angle:", round(angle), "degrees")
        else:
            lift.run(SPEED * moving)

    # Something is blocking the body: stop until the button is released.
    if moving != 0 and moving_time > 500 and lift.stalled():
        lift.stop()
        moving = 0
        hub.light.on(Color.RED)
        print("Blocked at", round(angle), "degrees")
        while hub.buttons.pressed():
            wait(10)

    if moving != 0:
        hub.light.on(Color.YELLOW)
    elif angle >= STANDING - 1:
        hub.light.on(Color.GREEN)

    wait(10)
    moving_time += 10
