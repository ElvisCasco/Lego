# Optimus Prime, stage 2: automatic test, no buttons needed
# Runs on Optimus's hub with Pybricks.
#
# Ports:  A = right wheel   B = left wheel   E = stand-up motor
# (right and left as if you were sitting in the truck)
#
# START WITH THE RED BODY LYING FLAT on the truck bed.
# The program beeps 3 times and then starts.
# To stop early, press the center button or Stop in Pybricks Code.

from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor
from pybricks.parameters import Port, Direction, Color
from pybricks.robotics import DriveBase
from pybricks.tools import wait

# Do the tests in this order:
# 1 = wheels only, hold the truck in the air
# 2 = drive as a truck, on the floor
# 3 = stand up and lie down, without driving
# 4 = everything: drive, stand up, roll as a robot, lie down
TEST = 1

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
        wait(10)
        time += 10
    lift.brake()
    hub.light.on(Color.GREEN if target else Color.BLUE)
    print("Body angle:", round(lift.angle() / GEAR_RATIO), "degrees")
    return True


def test_wheels():
    print("Both wheels forward")
    left.run(200)
    right.run(200)
    wait(2000)
    left.stop()
    right.stop()
    wait(1000)
    print("Only the RIGHT wheel forward")
    right.run_time(200, 2000)
    wait(1000)
    print("Only the LEFT wheel forward")
    left.run_time(200, 2000)


def drive_truck():
    print("Truck: forward, right, back again")
    base.settings(straight_speed=200, straight_acceleration=300,
                  turn_rate=120, turn_acceleration=300)
    base.straight(300)
    base.turn(90)
    base.turn(-90)
    base.straight(-300)
    base.stop()


def roll_robot():
    # The robot's chest faces the back of the truck,
    # so the robot goes forward when the truck drives backward.
    print("Robot: slowly forward, turn, back again")
    base.settings(straight_speed=80, straight_acceleration=100,
                  turn_rate=60, turn_acceleration=100)
    base.straight(-200)
    base.turn(90)
    base.turn(-90)
    base.straight(200)
    base.stop()


hub.light.on(Color.BLUE)
for number in range(3):
    hub.speaker.beep()
    wait(700)

if TEST == 1:
    test_wheels()

if TEST in (2, 4):
    drive_truck()
    wait(1000)

if TEST in (3, 4):
    if move_body(STANDING):
        wait(2000)
        if TEST == 4:
            roll_robot()
            wait(2000)
        move_body(0)

wait(1000)
