# Optimus Prime: a show without the remote
# Runs on Optimus's hub with Pybricks. It starts by itself after 3 beeps.
#
# 1. As a truck he drives a square of 25 cm.
# 2. He transforms into a robot.
# 3. Right arm up and down, left arm up and down, both arms up and down.
# 4. He lies down again, ready for the next start.
#
# Ports:  A and B = wheels   E = stand-up motor   D = his right arm
#         C = his left arm   F = distance sensor (optional)
#
# START WITH THE ARMS ALONG THE BODY, on a flat floor with about 60 cm of free
# space on all sides. If he is standing, he lies down first.
# To stop early, press the center button or Stop in Pybricks Code.

from ustruct import pack, unpack

from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, UltrasonicSensor
from pybricks.parameters import Axis, Color, Direction, Port, Side
from pybricks.robotics import DriveBase
from pybricks.tools import wait

# ---- Settings you can change ----
SIDE = 250            # side of the square in mm (250 = 25 cm)
TURN = "right"        # which way he turns at the corners: "right" or "left"
CORNER = 90           # degrees at each corner, measured with the gyro in his hub
LIE_DOWN = True       # False = he stays standing at the end

ARM_UP = 160          # 90 = straight forward, 160 = up
# Distance sensor: it can't measure well below about 50 mm. He brakes at 60 mm
# and rolls on a little, so he stops about 2 to 4 cm from the thing.
STOP_DISTANCE = 60
BACK_UP = 50          # mm that he then drives backward
FREE_DISTANCE = 160   # mm: he goes on when nothing is closer than this

# ---- Tested on the robot in stages 1 to 3 ----
LIFT_SPEED = 400
GEAR_RATIO = 24
STANDING = 90
ARM_SPEED = 120

hub = PrimeHub()
right_wheel = Motor(Port.A, Direction.CLOCKWISE)
left_wheel = Motor(Port.B, Direction.COUNTERCLOCKWISE)
lift = Motor(Port.E, Direction.COUNTERCLOCKWISE)
right_arm = Motor(Port.D, Direction.COUNTERCLOCKWISE)
left_arm = Motor(Port.C, Direction.CLOCKWISE)
for motor in (right_arm, left_arm):
    motor.reset_angle(0)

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
save_body()

try:
    eyes = UltrasonicSensor(Port.F)
except OSError:
    eyes = None

# 56 mm wheels, 96 mm apart.
base = DriveBase(left_wheel, right_wheel, wheel_diameter=56, axle_track=96)
base.settings(straight_speed=150, straight_acceleration=300,
              turn_rate=90, turn_acceleration=300)


def stop_show(reason):
    """Stop everything, show a red light and end the program."""
    base.stop()
    for motor in (lift, right_arm, left_arm):
        motor.stop()
    hub.light.on(Color.RED)
    print("Stopped:", reason)
    hub.speaker.beep(250, 400)
    wait(3000)
    raise SystemExit


def forward(distance):
    """Drive forward. If something is in front: back up, wait, and go on."""
    goal = base.distance() + distance
    while goal - base.distance() > 2:
        base.straight(goal - base.distance(), wait=False)
        while not base.done():
            if eyes and eyes.distance() <= STOP_DISTANCE:
                base.brake()
                back_up()
                break
            wait(10)


def back_up():
    """Drive backward and wait until the way is free."""
    print("Something is in front of him")
    hub.light.on(Color.ORANGE)
    wait(200)
    base.straight(-BACK_UP)
    hub.speaker.beep(300, 80)
    wait(30)
    hub.speaker.beep(300, 80)
    while eyes.distance() < FREE_DISTANCE:
        wait(50)
    wait(1000)
    hub.light.on(Color.BLUE)


# The hub stands upright, so first find out which of its sides is up.
UP = {Side.TOP: Axis.Z, Side.BOTTOM: -Axis.Z, Side.FRONT: Axis.X,
      Side.BACK: -Axis.X, Side.LEFT: Axis.Y, Side.RIGHT: -Axis.Y}


def square():
    """Four sides and four corners. The gyro measures the real turn."""
    clockwise = -UP[hub.imu.up()]
    start = hub.imu.rotation(clockwise)
    turn = CORNER if TURN == "right" else -CORNER
    use_gyro = True
    for corner in range(1, 5):
        forward(SIDE)
        wait(300)
        if use_gyro:
            # Turn, measure, and correct what is missing or too much.
            for attempt in range(5):
                error = start + corner * turn - hub.imu.rotation(clockwise)
                if abs(error) <= 1:
                    break
                if attempt and abs(error) > 45:
                    print("The gyro doesn't match: turning with the wheels only")
                    use_gyro = False
                    break
                base.turn(error)
                wait(300)
            print("Corner", corner, "- turned so far:",
                  round(hub.imu.rotation(clockwise) - start), "degrees")
        else:
            base.turn(turn)
            wait(300)
    base.stop()


def body(angle):
    """Move the body: 0 = truck, 90 = robot."""
    goal = angle * GEAR_RATIO
    going_up = goal > lift.angle()
    lift.run(LIFT_SPEED if going_up else -LIFT_SPEED)
    time = 0
    while (lift.angle() < goal) if going_up else (lift.angle() > goal):
        if time > 500 and lift.stalled():
            stop_show("the body is blocked")
        save_body()
        wait(10)
        time += 10
    lift.brake()
    save_body()


def arms(right, left):
    """Move both arms at the same time. 0 = down, 90 = forward, 160 = up."""
    jobs = []
    for arm, target in ((right_arm, right), (left_arm, left)):
        if abs(target - arm.angle()) > 3:
            going_up = target > arm.angle()
            arm.run(ARM_SPEED if going_up else -ARM_SPEED)
            jobs.append((arm, target, going_up))
    time = 0
    while jobs:
        for job in list(jobs):
            arm, target, going_up = job
            if (arm.angle() >= target) if going_up else (arm.angle() <= target):
                arm.hold()
                jobs.remove(job)
            elif time > 300 and arm.stalled():
                stop_show("an arm is blocked")
        wait(10)
        time += 10


# ---- The show ----
hub.light.on(Color.BLUE)
for number in range(3):
    hub.speaker.beep()
    wait(700)

if lift.angle() > 3 * GEAR_RATIO:
    body(0)             # he was standing: lie down first
square()
wait(500)

hub.light.on(Color.YELLOW)
body(STANDING)
hub.light.on(Color.GREEN)
wait(1000)

arms(ARM_UP, 0)         # right arm up
wait(500)
arms(0, 0)              # and down
wait(500)
arms(0, ARM_UP)         # left arm up
wait(500)
arms(0, 0)              # and down
wait(500)
arms(ARM_UP, ARM_UP)    # both arms up
wait(500)
arms(0, 0)              # and down
wait(1000)

if LIE_DOWN:
    hub.light.on(Color.YELLOW)
    body(0)
    hub.light.on(Color.BLUE)

print("The show is finished.")
wait(1000)
