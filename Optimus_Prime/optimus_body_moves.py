# Optimus Prime: move the body up and down from the program, no remote needed
# Runs on Optimus's hub with Pybricks. Only the stand-up motor (port E) moves.
#
# KEEP THE ARMS ALONG THE BODY, and keep the space around him free.
# Body angles:  0 = lying flat (truck)   45 = halfway   90 = standing (robot)
# To stop early, press the center button or Stop in Pybricks Code.

from ustruct import pack, unpack

from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor
from pybricks.parameters import Color, Direction, Port
from pybricks.tools import wait

# Where the body is NOW. None = the hub remembers it from the last time.
# If it remembers wrong, write 0 (lying flat) or 90 (standing) here, once.
START = None

GEAR_RATIO = 24    # 24 motor turns = 1 turn of the body
MAX_SPEED = 400    # fastest speed tested on the robot

hub = PrimeHub()
lift = Motor(Port.E, Direction.COUNTERCLOCKWISE)

# ---- Memory: the hub remembers where the body is, also after a stop ----
# It saves the motor's counter and its built-in marker. If the marker doesn't
# match at the next start, the motor was turned by hand: then the program
# counts as if he lies flat.
MEMORY = b"OPT1"
to_marker = 0           # marker = counter + to_marker


def set_body(angle):
    """Tell the program where the body is now, in motor degrees."""
    global to_marker
    to_marker += lift.angle() - angle
    lift.reset_angle(angle)


def save_body():
    angle = lift.angle()
    hub.system.storage(0, write=MEMORY + pack("<ii", angle, angle + to_marker))


def remembered_body():
    """Motor degrees at the last stop (flat = 0), or None if not known."""
    data = hub.system.storage(0, read=12)
    if data[:4] == MEMORY:
        angle, marker = unpack("<ii", data[4:])
        moved = (lift.angle() - marker + 180) % 360 - 180
        if abs(moved) <= 45:
            return angle + moved
    return None


set_body(remembered_body() or 0 if START is None else START * GEAR_RATIO)
save_body()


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
            save_body()
            wait(10)
            time += 10
        lift.brake()
        save_body()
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
