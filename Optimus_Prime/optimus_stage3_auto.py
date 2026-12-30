# Optimus Prime, stage 3: automatic test of the two independent arms, no buttons needed
# Runs on Optimus's hub with Pybricks.
#
# Ports:  A = right wheel   B = left wheel   E = stand-up motor
#         D = his right arm   C = his left arm
# (this test does not use the wheels)
#
# START WITH THE ARMS ALONG THE BODY, hands towards the big gear.
# Tests 0, 3 and 5: he must be LYING FLAT on the truck bed.
# Tests 1, 2 and 4: he must already be STANDING.
# The program beeps 3 times and then starts.
# To stop early, press the center button or Stop in Pybricks Code.

from ustruct import pack, unpack

from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor
from pybricks.parameters import Port, Direction, Color
from pybricks.tools import wait

# 0 = stand up, wait 3 seconds and go back to lying flat
# 1 = small test: right arm 15 degrees forward and back, then the left arm
# 2 = right arm up and down, left arm up and down, then in turns
# 3 = everything: stand up, move the arms, lie down
# 4 = only lie down (he must be standing, with the arms down)
# 5 = only stand up, and stay standing (to build the arms, and before tests 1 and 2)
TEST = 1

# His right arm: tested on the robot with the first version of the arms.
RIGHT_ARM_DIRECTION = Direction.COUNTERCLOCKWISE
# His left motor is mirrored, so it turns the other way.
LEFT_ARM_DIRECTION = Direction.CLOCKWISE
# If an arm goes BACKWARD (towards the hub) in test 1,
# change the direction of that arm.

# Tested on the robot in stage 1: COUNTERCLOCKWISE goes up.
LIFT_DIRECTION = Direction.COUNTERCLOCKWISE

LIFT_SPEED = 400   # motor speed in degrees per second
GEAR_RATIO = 24    # worm gear and 24-tooth gear
STANDING = 90      # angle of the body when it stands, in degrees

ARM_SPEED = 120    # degrees per second
FORWARD = 90       # arms straight forward
UP = 160           # arms up

hub = PrimeHub()
lift = Motor(Port.E, LIFT_DIRECTION)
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


set_body(remembered_body() or 0)
if TEST in (1, 2, 3):
    # Tests 0, 4 and 5 also work without the arm motors.
    right_arm = Motor(Port.D, RIGHT_ARM_DIRECTION)
    left_arm = Motor(Port.C, LEFT_ARM_DIRECTION)
    right_arm.reset_angle(0)
    left_arm.reset_angle(0)


def move_body(target):
    """Turn the body to the target angle. Returns False if it was blocked."""
    goal = target * GEAR_RATIO
    going_up = goal > lift.angle()
    hub.light.on(Color.YELLOW)
    lift.run(LIFT_SPEED if going_up else -LIFT_SPEED)
    time = 0
    while (lift.angle() < goal) if going_up else (lift.angle() > goal):
        if time > 500 and lift.stalled():
            lift.stop()
            hub.light.on(Color.RED)
            print("Blocked at", round(lift.angle() / GEAR_RATIO), "degrees")
            return False
        save_body()
        wait(10)
        time += 10
    lift.brake()
    save_body()
    hub.light.on(Color.GREEN if target else Color.BLUE)
    print("Body angle:", round(lift.angle() / GEAR_RATIO), "degrees")
    return True


def move_arms(right_target, left_target):
    """Move each arm to its own angle, both at the same time.

    0 = down, 90 = forward, 160 = up.
    Returns False if an arm was blocked.
    """
    jobs = []
    for name, arm, target in (("Right", right_arm, right_target),
                              ("Left", left_arm, left_target)):
        if abs(target - arm.angle()) > 3:
            going_up = target > arm.angle()
            arm.run(ARM_SPEED if going_up else -ARM_SPEED)
            jobs.append((name, arm, target, going_up))
    time = 0
    while jobs:
        for job in list(jobs):
            name, arm, target, going_up = job
            if (arm.angle() >= target) if going_up else (arm.angle() <= target):
                arm.hold()
                jobs.remove(job)
            elif time > 300 and arm.stalled():
                right_arm.stop()
                left_arm.stop()
                hub.light.on(Color.RED)
                print(name, "arm blocked at", arm.angle(), "degrees")
                return False
        wait(10)
        time += 10
    print("Arms: right", right_arm.angle(), "left", left_arm.angle())
    return True


def do_moves(moves):
    """Do a list of (right, left) positions. Returns False if blocked."""
    for right_target, left_target in moves:
        if not move_arms(right_target, left_target):
            return False
        wait(700)
    return True


ARM_SHOW = (
    (UP, 0),             # right arm up
    (0, 0),
    (0, UP),             # left arm up
    (0, 0),
    (FORWARD, 0),        # punches, right and left in turns
    (0, FORWARD),
    (FORWARD, 0),
    (0, FORWARD),
    (UP, UP),            # both up
    (0, 0),
)


hub.light.on(Color.BLUE)
for number in range(3):
    hub.speaker.beep()
    wait(700)

if TEST == 0:
    if move_body(STANDING):
        wait(3000)
        move_body(0)

if TEST == 1:
    do_moves(((15, 0), (0, 0), (0, 15), (0, 0)))

if TEST == 2:
    do_moves(ARM_SHOW)

if TEST == 3:
    if move_body(STANDING):
        wait(1000)
        # He only lies down if the arms are back along the body.
        if do_moves(ARM_SHOW):
            wait(1000)
            move_body(0)

if TEST == 4:
    # You say that he is standing. That counts more than the memory.
    if lift.angle() < 5 * GEAR_RATIO:
        set_body(STANDING * GEAR_RATIO)
    move_body(0)

if TEST == 5:
    move_body(STANDING)

wait(1000)
