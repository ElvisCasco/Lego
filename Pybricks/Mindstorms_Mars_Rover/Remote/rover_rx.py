# Remote-controlled Mars Exploration Rover (LEGO MINDSTORMS 51515), Pybricks.
# Drives like the Pybricks StarterBot (arcade mode), and finds rocks.
#
# Run with Pybricks (https://code.pybricks.com), NOT the LEGO app: hub-to-hub
# messages only exist in Pybricks. The remote hub runs remote_tx.py (or the
# StarterBot's starterbot_remote_RemoteX.py: the remote is the same).
# Remote building instructions: exploration_rover_remote_building_instructions.pdf.
#
# Arcade mode, as in the StarterBot:
#   left lever  (remote port E) = forward / reverse (throttle)
#   right lever (remote port F) = steering
# If a control feels inverted, change THROTTLE_SIGN and/or TURN_SIGN to -1.
#
# Rover ports (different from the StarterBot):
#   A = Color sensor        B = Distance sensor
#   C = left front wheel (it also swings the scan arm)   D = right front wheel
#   E = left rear wheels    F = right rear wheels (geared)
#
# What the rover does on its own while you drive:
#   - Obstacle closer than OBSTACLE_MM: stops, backs up, then turns right.
#   - Found a rock (red or yellow under the color sensor): stops, plays the
#     rock sound, scrolls "I've found a rock!" on the hub and swings the scan
#     arm for at least SCAN_TIME_MS.
#     Then you drive on. The same rock is not scanned again until the
#     sensor has seen the floor.
#   - No signal from the remote: the wheels stop.
# Sounds, so you do not need to see the hub:
#   ready (floor measured) = one short beep
#   remote connected       = two rising beeps
#   signal lost            = two falling beeps
#   obstacle               = one low beep
#   found a rock           = three quick high beeps
# The same events are also printed in the Pybricks Code window.
#
# Start: put the rover on the floor with the color sensor at its lowest point,
# pointing at the floor. Start this program first, then the remote. The
# program measures the floor color first, so the floor is not taken for a rock.

from pybricks.hubs import InventorHub
from pybricks.parameters import Color, Direction, Icon, Port
from pybricks.pupdevices import ColorSensor, Motor, UltrasonicSensor
from pybricks.tools import StopWatch, wait

# ---- Settings you can tune ----
THROTTLE_SIGN = 1
TURN_SIGN = 1
DEADZONE = 8            # lever angle (degrees) that still counts as "stop"
GAIN = 12               # wheel speed (deg/s) per degree of lever angle:
                        # full speed at about 33 degrees of lever
MAX_SPEED = 400         # wheel speed limit, deg/s. The rear motors turn 2.5x
                        # faster than their wheels (1000 deg/s at 400), which is
                        # about their limit: going higher, the rear wheels could
                        # not keep up with the front ones.

OBSTACLE_MM = 180       # react to obstacles closer than this
BACKUP_SPEED = 350      # deg/s
BACKUP_MS = 700         # how long to back up
TURN_SPEED = 350        # deg/s, spinning on the spot
TURN_MS = 650           # how long to turn right
OBSTACLE_COOLDOWN_MS = 1200

ROCK_COLORS = (Color.RED, Color.YELLOW)
SCAN_TIME_MS = 3000     # how long the scan arm swings over a rock
ARM_SPEED = 100         # deg/s of the front left motor while scanning
ROCK_MESSAGE = "I've found a rock!"   # scrolled on the hub while the arm scans
TEXT_ON, TEXT_OFF = 200, 30   # ms each letter is shown, and the gap between letters

CONFIRM_READS = 3       # a sensor must see the same thing this many times in a
                        # row (about 60 ms) before the rover reacts. This stops
                        # one wrong reading from making it stop or turn.

SOUND_VOLUME = 100      # 0 to 100
# Sounds: (frequency in Hz, duration in ms) for each note
SOUND_READY     = ((600, 120),)
SOUND_CONNECTED = ((500, 100), (800, 150))
SOUND_LOST      = ((800, 100), (400, 200))
SOUND_OBSTACLE  = ((250, 300),)
SOUND_ROCK      = ((1200, 70), (1200, 70), (1500, 120))

REAR_GEARS = (8, 24, 12, 20)
HEART_BEAT = [Icon.HEART * i / 100 for i in list(range(0, 100, 4)) + list(range(100, 0, -4))]

# ---- Hub and radio (channel 0): works with Pybricks 4 (BLERadio) and with older firmware ----
try:
    from pybricks.messaging import BLERadio
    hub = InventorHub()
    observe = BLERadio(observe_channels=[0]).observe
except ImportError:
    hub = InventorHub(observe_channels=[0])
    observe = hub.ble.observe

# ---- Motors and sensors (same as Autonomous/Pybricks_Rover.py, which works on the robot) ----
left_rear = Motor(Port.E, Direction.CLOCKWISE, REAR_GEARS)
right_rear = Motor(Port.F, Direction.COUNTERCLOCKWISE, REAR_GEARS)
left_front = Motor(Port.C, Direction.COUNTERCLOCKWISE)
right_front = Motor(Port.D, Direction.CLOCKWISE)

mast_cam = UltrasonicSensor(Port.B)   # distance sensor
sherloc = ColorSensor(Port.A)         # color sensor


def play(notes):
    for freq, ms in notes:
        hub.speaker.beep(freq, ms)
        wait(30)


def clamp(value, low, high):
    return max(low, min(high, value))


def deadzone(value, zone):
    if -zone < value < zone:
        return 0
    return value


def drive(left_speed, right_speed):
    left_rear.run(left_speed)
    left_front.run(left_speed)
    right_rear.run(right_speed)
    right_front.run(right_speed)


def stop():
    for m in (left_rear, left_front, right_rear, right_front):
        m.stop()


def backup_and_turn_right():
    stop()
    print("Obstacle: backing up and turning right")
    hub.display.icon(Icon.FALSE)
    play(SOUND_OBSTACLE)
    drive(-BACKUP_SPEED, -BACKUP_SPEED)
    wait(BACKUP_MS)
    drive(TURN_SPEED, -TURN_SPEED)
    wait(TURN_MS)
    stop()
    hub.display.animate(HEART_BEAT, 30)


def scan_rock():
    # As in the Pybricks Exploration Rover program: stop and turn the front
    # left motor, which swings the scan arm over the rock.
    stop()
    print("I've found a rock! Scanning it")
    play(SOUND_ROCK)
    left_front.run(ARM_SPEED)
    watch = StopWatch()
    hub.display.text(ROCK_MESSAGE, TEXT_ON, TEXT_OFF)
    hub.display.icon(Icon.CIRCLE)
    # Keep scanning for the rest of SCAN_TIME_MS, if the message was shorter.
    while watch.time() < SCAN_TIME_MS:
        wait(10)
    left_front.stop()
    hub.display.animate(HEART_BEAT, 30)
    print("Scan finished: drive on")


# ---- Start: measure the floor color ----
hub.light.on(Color.ORANGE)
floor_color = sherloc.hsv()
sherloc.detectable_colors(ROCK_COLORS + (floor_color, Color.NONE))
hub.display.animate(HEART_BEAT, 30)
hub.speaker.volume(SOUND_VOLUME)
play(SOUND_READY)
print("Floor measured. Start the remote.")

timer = StopWatch()
last_obstacle = -OBSTACLE_COOLDOWN_MS
near_count = 0          # readings in a row with an obstacle close
rock_count = 0          # readings in a row with a rock color
rock_done = False       # this rock was already scanned
connected = False

# ---- Main loop ----
while True:
    now = timer.time()

    # Obstacle: back up and turn right.
    near_count = near_count + 1 if mast_cam.distance() < OBSTACLE_MM else 0
    if near_count >= CONFIRM_READS and now - last_obstacle >= OBSTACLE_COOLDOWN_MS:
        backup_and_turn_right()
        near_count = 0
        last_obstacle = timer.time()
        continue

    # Found a rock: scan it once. The sensor must see the floor again
    # before the next rock is scanned.
    if sherloc.color() in ROCK_COLORS:
        rock_count += 1
    else:
        rock_count = 0
        rock_done = False
    if rock_count >= CONFIRM_READS and not rock_done:
        rock_done = True
        scan_rock()
        continue

    # The remote sends [left lever angle, right lever angle].
    data = observe(0)
    if data is None:
        # No signal: remote not started, out of range or switched off.
        stop()
        hub.light.on(Color.RED)
        if connected:
            connected = False
            print("Signal lost: stopped")
            play(SOUND_LOST)
        wait(50)
        continue
    hub.light.on(Color.GREEN)
    if not connected:
        connected = True
        print("Remote connected")
        play(SOUND_CONNECTED)

    # Arcade mixing, as in the StarterBot.
    l_cmd, r_cmd = data[0], data[1]
    throttle = deadzone(l_cmd, DEADZONE) * GAIN * THROTTLE_SIGN
    turn = deadzone(r_cmd, DEADZONE) * GAIN * TURN_SIGN
    left_speed = int(clamp(throttle + turn, -MAX_SPEED, MAX_SPEED))
    right_speed = int(clamp(throttle - turn, -MAX_SPEED, MAX_SPEED))

    if left_speed == 0 and right_speed == 0:
        stop()
    else:
        drive(left_speed, right_speed)

    wait(20)
