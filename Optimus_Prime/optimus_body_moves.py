# Optimus Prime: move the body up and down from the program, no remote needed
# Runs on Optimus's hub with Pybricks. Only the stand-up motor (port E) moves.
#
# KEEP THE ARMS ALONG THE BODY, and keep the space around him free.
# Body angles:  0 = lying flat (truck)   45 = halfway   90 = standing (robot)
# To stop early, press the center button or Stop in Pybricks Code.

from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor
from pybricks.parameters import Color, Direction, Port
from pybricks.tools import wait

# Where the body is NOW, before you start: 0 = lying flat, 90 = standing.
# This must be right, because the program counts from here.
START = 0

GEAR_RATIO = 24    # 24 motor turns = 1 turn of the body
MAX_SPEED = 400    # fastest speed tested on the robot

hub = PrimeHub()
lift = Motor(Port.E, Direction.COUNTERCLOCKWISE)
lift.reset_angle(START * GEAR_RATIO)


def body(angle, speed=400):
    """Move the body to an angle from 0 to 90. speed: 50 (slow) to 400 (fast)."""
    goal = max(0, min(90, angle)) * GEAR_RATIO
    speed = max(50, min(MAX_SPEED, speed))
    going_up = goal > lift.angle()
    hub.light.on(Color.YELLOW)
    if abs(goal - lift.angle()) > 10:
        lift.run(speed if going_up else -speed)
        time = 0
        while (lift.angle() < goal) if going_up else (lift.angle() > goal):
            if time > 500 and lift.stalled():
                lift.stop()
                hub.light.on(Color.RED)
                print("Blocked at", round(lift.angle() / GEAR_RATIO), "degrees")
                wait(3000)
                raise SystemExit
            wait(10)
            time += 10
        lift.brake()
    hub.light.on(Color.GREEN)
    print("Body at", round(lift.angle() / GEAR_RATIO), "degrees")


for number in range(3):
    hub.speaker.beep()
    wait(700)

# ---- YOUR MOVES: change, add or remove lines here ----

body(90)              # stand up
wait(2000)            # wait 2 seconds (2000 milliseconds)
body(45)              # halfway down
wait(1000)
body(90, speed=200)   # up again, at half speed
wait(1000)

for number in range(3):   # bow 3 times
    body(70)
    body(90)

wait(1000)
body(0)               # lie down flat
