# Optimus Prime, stage 5: program for OPTIMUS, driven with the two-lever remote
# Runs on Optimus's hub with Pybricks. The remote runs optimus_stage5_remote.py.
#
# Ports:  A and B = wheels   E = stand-up motor
#         D = his right arm   C = his left arm
#
# START WITH HIM LYING FLAT (truck), ARMS ALONG THE BODY.
# The program counts all angles from there. Before you stop it, transform him
# back into a truck. If he is still standing after a stop, lay him down with
# optimus_stage3_auto.py, TEST = 4.
#
# Arrow buttons on his own hub, also without the remote:
#         next to port F (>) = stand up   next to port E (<) = lie down
#         either one while he transforms = stop
#
# Light:  red = no remote, or something is blocked   blue = truck
#         yellow = transforming, or stopped halfway  green = robot, driving
#         magenta = robot, the levers move the arms
#         white = the levers move the body up and down

from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor
from pybricks.parameters import Button, Color, Direction, Port
from pybricks.tools import StopWatch, wait

CHANNEL = 5   # the same number as in optimus_stage5_remote.py

# ---- Settings you can change ----
TRUCK_SPEED = 500   # wheels, degrees per second with the levers fully pushed
ROBOT_SPEED = 180   # slower when he stands, so that he doesn't fall over
TRUCK_RAMP = 600    # how fast the speed may change, degrees per second, per second
ROBOT_RAMP = 200
ARM_SPEED = 120     # degrees per second with the lever fully pushed
ARM_UP = 160        # highest arm position: 0 = down, 90 = forward, 160 = up

# ---- Tested on the robot in stages 1 to 3 ----
LIFT_SPEED = 400
GEAR_RATIO = 24
STANDING = 90

LEVER_MAX = 45      # lever angle that counts as fully pushed
DEADZONE = 8        # smaller lever angles count as the middle

# The radio works with Pybricks 4 (BLERadio) and with older firmware.
try:
    from pybricks.messaging import BLERadio
    hub = PrimeHub()
    observe = BLERadio(observe_channels=[CHANNEL]).observe
except ImportError:
    hub = PrimeHub(observe_channels=[CHANNEL])
    observe = hub.ble.observe

# Forward = the way the truck drives, cab in front.
wheel_a = Motor(Port.A, Direction.CLOCKWISE)
wheel_b = Motor(Port.B, Direction.COUNTERCLOCKWISE)
lift = Motor(Port.E, Direction.COUNTERCLOCKWISE)
right_arm = Motor(Port.D, Direction.COUNTERCLOCKWISE)
left_arm = Motor(Port.C, Direction.CLOCKWISE)
for motor in (lift, right_arm, left_arm):
    motor.reset_angle(0)

SOUND_READY = ((600, 120),)
SOUND_CONNECTED = ((500, 100), (800, 150))
SOUND_LOST = ((800, 100), (400, 200))
SOUND_ARMS = ((900, 80), (900, 80))
SOUND_DRIVE = ((900, 80),)
SOUND_BODY = ((900, 80), (900, 80), (900, 80))
SOUND_NO = ((250, 200),)
SOUND_TRANSFORM = ((400, 80), (600, 80), (800, 80), (1000, 120))


def play(notes):
    for frequency, duration in notes:
        hub.speaker.beep(frequency, duration)
        wait(30)


def lever(angle):
    """Lever angle to a number from -1 to 1, with 0 around the middle."""
    if abs(angle) < DEADZONE:
        return 0
    return max(-1, min(1, angle / LEVER_MAX))


def ramp(speed, wanted, step):
    """Move the speed towards the wanted speed, at most one step."""
    return max(speed - step, min(speed + step, wanted))


def pressed(new, old):
    """True if the press counter went up. A restarted remote doesn't count."""
    return 1 <= (new - old) % 100 <= 3


class Joint:
    """An arm or the body: follows a lever and stops at its limits."""

    def __init__(self, motor, top, speed, stop, stall_time):
        self.motor = motor
        self.top = top          # highest motor angle; the lowest is 0
        self.speed = speed      # motor speed with the lever fully pushed
        self.stop = stop        # how to stop: motor.hold or motor.brake
        self.stall_time = stall_time
        self.direction = 0      # 1 = going up, -1 = going down, 0 = holding
        self.blocked = 0        # direction in which something is in the way
        self.watch = StopWatch()

    def hold(self):
        if self.direction:
            self.stop()
            self.direction = 0

    def move(self, value):
        """value: -1 (down, full speed) to 1 (up). Returns True if blocked now."""
        direction = 1 if value > 0 else -1 if value < 0 else 0
        if direction != self.blocked:
            self.blocked = 0
        angle = self.motor.angle()
        at_end = angle >= self.top if direction > 0 else angle <= 0
        if not direction or at_end or self.blocked:
            self.hold()
            return False
        if direction != self.direction:
            self.direction = direction
            self.watch.reset()
        self.motor.run(int(value * self.speed))
        if self.watch.time() > self.stall_time and self.motor.stalled():
            self.hold()
            self.blocked = direction
            return True
        return False

    def lower(self):
        """Go down. Returns True when the arm is along the body."""
        if self.motor.angle() <= 3:
            self.hold()
            return True
        self.move(-1)
        return False


arms = (Joint(left_arm, ARM_UP, ARM_SPEED, left_arm.hold, 300),
        Joint(right_arm, ARM_UP, ARM_SPEED, right_arm.hold, 300))
# The worm gear holds the body, so its motor only has to brake.
body = Joint(lift, STANDING * GEAR_RATIO, LIFT_SPEED, lift.brake, 500)

# BODY = the levers move the body, at any angle
TRUCK, ROBOT, MOVING, HALFWAY, BODY = range(5)
state = TRUCK
goal = 0                # where the body is going: 0 = flat, STANDING = up
lifting = False         # the stand-up motor is running
arm_mode = False        # the levers move the arms instead of the wheels
blocked = False
connected = False
need_middle = True      # the levers must be in the middle before they work
counts = None           # press counters of the remote
hub_before = ()         # buttons of his own hub that were already pressed
speed_a = speed_b = 0
sound = None
lift_watch = StopWatch()
clock = StopWatch()

hub.light.on(Color.RED)
play(SOUND_READY)
print("Ready. Waiting for the remote.")
clock.reset()


def stop_body():
    """Stop halfway. The worm gear holds him."""
    global state, lifting
    lift.brake()
    lifting = False
    for arm in arms:
        arm.hold()
    state = HALFWAY


while True:
    # Time since the last round, for the ramps.
    elapsed = min(clock.time(), 50)
    clock.reset()

    # ---- Remote ----
    data = observe(CHANNEL)
    if data is not None and len(data) != 5:
        data = None
    if (data is not None) != connected:
        connected = data is not None
        sound = SOUND_CONNECTED if connected else SOUND_LOST
        need_middle = True
        counts = None
        if not connected and state == MOVING:
            stop_body()

    left_lever = right_lever = 0
    # Buttons on his own hub.
    hub_pressed = hub.buttons.pressed()
    press_robot = Button.RIGHT in hub_pressed and Button.RIGHT not in hub_before
    press_truck = Button.LEFT in hub_pressed and Button.LEFT not in hub_before
    hub_before = hub_pressed
    press_levers = False
    if connected:
        left_lever, right_lever = lever(data[0]), lever(data[1])
        if counts:
            press_robot = press_robot or pressed(data[2], counts[0])
            press_truck = press_truck or pressed(data[3], counts[1])
            press_levers = pressed(data[4], counts[2])
        counts = data[2:5]
        if need_middle:
            if left_lever == 0 and right_lever == 0:
                need_middle = False
            left_lever = right_lever = 0

    # ---- Buttons ----
    already = (state == ROBOT and press_robot) or (state == TRUCK and press_truck)
    if already:
        sound = SOUND_NO
    elif press_robot or press_truck:
        blocked = False
        for joint in arms + (body,):
            joint.blocked = 0
        need_middle = True
        left_lever = right_lever = 0
        if state == BODY:
            body.hold()
            lifting = False
        if state == MOVING:
            stop_body()
        else:
            goal = STANDING if press_robot else 0
            state = MOVING
            arm_mode = False
            sound = SOUND_TRANSFORM
    elif press_levers:
        # Robot: drive, arms, body, drive...   Truck: drive, body, drive...
        angle = lift.angle() / GEAR_RATIO
        need_middle = True
        left_lever = right_lever = 0
        if state == MOVING:
            sound = SOUND_NO
        elif state == ROBOT and not arm_mode:
            arm_mode = True
            sound = SOUND_ARMS
            print("Levers: arms")
        elif state != BODY:
            state = BODY
            arm_mode = False
            blocked = False
            for joint in arms + (body,):
                joint.blocked = 0
            sound = SOUND_BODY
            print("Levers: body")
        elif angle >= STANDING - 1.5 or angle <= 1.5:
            # He only drives when he is completely up or down.
            body.hold()
            lifting = False
            blocked = False
            state = ROBOT if angle > 45 else TRUCK
            sound = SOUND_DRIVE
            print("Levers: drive")
        else:
            sound = SOUND_NO
            print("Halfway: move the body all the way up or down first")

    # ---- Wheels ----
    wanted_a = wanted_b = 0
    if state == TRUCK:
        wanted_a = right_lever * TRUCK_SPEED
        wanted_b = left_lever * TRUCK_SPEED
    elif state == ROBOT and not arm_mode:
        # His chest faces the back of the truck. So forward is the other way,
        # and the wheel in port A is on his left.
        wanted_a = -left_lever * ROBOT_SPEED
        wanted_b = -right_lever * ROBOT_SPEED
    step = (TRUCK_RAMP if lift.angle() < 10 * GEAR_RATIO else ROBOT_RAMP) * elapsed / 1000
    speed_a = ramp(speed_a, wanted_a, step)
    speed_b = ramp(speed_b, wanted_b, step)
    wheel_a.run(int(speed_a))
    wheel_b.run(int(speed_b))
    rolling = speed_a != 0 or speed_b != 0

    # ---- Arms ----
    if state == ROBOT:
        for arm, value in zip(arms, (left_lever, right_lever)):
            if arm.move(value if arm_mode else 0):
                print("Arm blocked at", arm.motor.angle(), "degrees")
        # Red light until the lever is let go.
        blocked = any(arm.blocked for arm in arms)

    # ---- Body with the levers: the one that is pushed further counts ----
    if state == BODY:
        value = left_lever if abs(left_lever) > abs(right_lever) else right_lever
        if not connected or value == 0:
            for joint in arms + (body,):
                joint.hold()
                joint.blocked = 0
            blocked = False
        elif not rolling and not sound:
            # The arms go down first, as soon as a lever is pushed.
            ready = [arm.lower() for arm in arms]
            if any(arm.blocked for arm in arms):
                stop_body()
                blocked = True
                print("Arm blocked on the way down")
            elif all(ready):
                if body.move(value):
                    print("Body blocked at", round(lift.angle() / GEAR_RATIO), "degrees")
                blocked = body.blocked != 0
        else:
            body.hold()
        lifting = body.direction != 0

    # ---- Sounds: only when nothing moves, because a beep holds up the program ----
    if sound and not rolling and not lifting and not any(arm.direction for arm in arms):
        play(sound)
        sound = None
        clock.reset()

    # ---- Transform: first the wheels stop, then the arms go down, then the body moves ----
    if state == MOVING and not rolling and not sound:
        if not lifting and goal and lift.angle() >= STANDING * GEAR_RATIO:
            # Stopped before the body moved: he is still standing.
            state = ROBOT
            for arm in arms:
                arm.hold()
        elif not lifting:
            ready = [arm.lower() for arm in arms]
            if any(arm.blocked for arm in arms):
                stop_body()
                blocked = True
                print("Arm blocked on the way down")
            elif all(ready):
                lifting = True
                lift_watch.reset()
                lift.run(LIFT_SPEED if goal else -LIFT_SPEED)
        else:
            angle = lift.angle()
            if (angle >= STANDING * GEAR_RATIO) if goal else (angle <= 0):
                lift.brake()
                lifting = False
                state = ROBOT if goal else TRUCK
                need_middle = True
                print("Body angle:", round(angle / GEAR_RATIO), "degrees")
            elif lift_watch.time() > 500 and lift.stalled():
                stop_body()
                blocked = True
                print("Body blocked at", round(angle / GEAR_RATIO), "degrees")

    # ---- Light ----
    if blocked or (not connected and state != MOVING):
        hub.light.on(Color.RED)
    elif state == TRUCK:
        hub.light.on(Color.BLUE)
    elif state == ROBOT:
        hub.light.on(Color.MAGENTA if arm_mode else Color.GREEN)
    elif state == BODY:
        hub.light.on(Color.WHITE)
    else:
        hub.light.on(Color.YELLOW)

    wait(10)
