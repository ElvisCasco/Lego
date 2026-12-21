from pybricks.hubs import PrimeHub
from pybricks.messaging import BLERadio
from pybricks.parameters import Color, Direction, Port
from pybricks.pupdevices import ColorSensor, Motor, UltrasonicSensor
from pybricks.tools import StopWatch, wait

# RobotX hub mounted on StarterBot.
# Arcade mode:
# - Left lever (RemoteX port E) = forward/reverse (throttle)
# - Right lever (RemoteX port F) = steering (turn)
#
# If controls feel inverted, flip THROTTLE_SIGN and/or TURN_SIGN.

hub = PrimeHub()
radio = BLERadio(0, [0])
left = Motor(Port.A, Direction.COUNTERCLOCKWISE)
right = Motor(Port.B, Direction.CLOCKWISE)
color_sensor = ColorSensor(Port.C)
distance_sensor = UltrasonicSensor(Port.D)

THROTTLE_SIGN = 1
TURN_SIGN = 1
DEADZONE = 8
GAIN = 20
MAX_SPEED = 900

# Sensor behavior profiles.
PROFILES = {
    "INDOOR": {
        "OBSTACLE_MM": 180,
        "BACKUP_SPEED": 450,
        "BACKUP_MM": 60,
        "TURN_SPEED": 400,
        "RIGHT_TURN_DEG": 160,
        "NUDGE_TIME_MS": 250,
        "NUDGE_SLOW": 220,
        "NUDGE_FAST": 460,
        "COLOR_COOLDOWN_MS": 600,
        "OBSTACLE_COOLDOWN_MS": 1200,
        "SAT_MIN": 20,
        "VAL_MIN": 15,
    },
    "BRIGHT_LIGHT": {
        "OBSTACLE_MM": 170,
        "BACKUP_SPEED": 450,
        "BACKUP_MM": 60,
        "TURN_SPEED": 400,
        "RIGHT_TURN_DEG": 160,
        "NUDGE_TIME_MS": 220,
        "NUDGE_SLOW": 210,
        "NUDGE_FAST": 440,
        "COLOR_COOLDOWN_MS": 700,
        "OBSTACLE_COOLDOWN_MS": 1300,
        "SAT_MIN": 28,
        "VAL_MIN": 20,
    },
    "LOW_LIGHT": {
        "OBSTACLE_MM": 190,
        "BACKUP_SPEED": 430,
        "BACKUP_MM": 60,
        "TURN_SPEED": 380,
        "RIGHT_TURN_DEG": 155,
        "NUDGE_TIME_MS": 280,
        "NUDGE_SLOW": 220,
        "NUDGE_FAST": 430,
        "COLOR_COOLDOWN_MS": 650,
        "OBSTACLE_COOLDOWN_MS": 1300,
        "SAT_MIN": 14,
        "VAL_MIN": 8,
    },
}

# Change only this value to switch tuning profile.
ACTIVE_PROFILE = "INDOOR"

WHEEL_DIAMETER_MM = 56

cfg = PROFILES[ACTIVE_PROFILE]
OBSTACLE_MM = cfg["OBSTACLE_MM"]
BACKUP_SPEED = cfg["BACKUP_SPEED"]
BACKUP_MM = cfg["BACKUP_MM"]
TURN_SPEED = cfg["TURN_SPEED"]
RIGHT_TURN_DEG = cfg["RIGHT_TURN_DEG"]
NUDGE_TIME_MS = cfg["NUDGE_TIME_MS"]
NUDGE_SLOW = cfg["NUDGE_SLOW"]
NUDGE_FAST = cfg["NUDGE_FAST"]
COLOR_COOLDOWN_MS = cfg["COLOR_COOLDOWN_MS"]
OBSTACLE_COOLDOWN_MS = cfg["OBSTACLE_COOLDOWN_MS"]
SAT_MIN = cfg["SAT_MIN"]
VAL_MIN = cfg["VAL_MIN"]

backup_deg = int(360 * BACKUP_MM / (3.1416 * WHEEL_DIAMETER_MM))
timer = StopWatch()
last_color_reaction = -COLOR_COOLDOWN_MS
last_obstacle_reaction = -OBSTACLE_COOLDOWN_MS


def clamp(value, low, high):
    if value < low:
        return low
    if value > high:
        return high
    return value


def deadzone(value, zone):
    if -abs(zone) < value < abs(zone):
        return 0
    return value


def backup_and_turn_right():
    # Move backward ~5 cm.
    left.run_angle(BACKUP_SPEED, -backup_deg, wait=False)
    right.run_angle(BACKUP_SPEED, -backup_deg)

    # Turn right in place.
    left.run_angle(TURN_SPEED, RIGHT_TURN_DEG, wait=False)
    right.run_angle(TURN_SPEED, -RIGHT_TURN_DEG)


def nudge_left():
    left.run(NUDGE_SLOW)
    right.run(NUDGE_FAST)
    wait(NUDGE_TIME_MS)
    left.stop()
    right.stop()


def nudge_right():
    left.run(NUDGE_FAST)
    right.run(NUDGE_SLOW)
    wait(NUDGE_TIME_MS)
    left.stop()
    right.stop()


def detect_block_color():
    # Use HSV for more stable block detection under varying lighting.
    hsv = color_sensor.hsv()
    h = hsv.h
    s = hsv.s
    v = hsv.v

    # Ignore weak/very dark readings.
    if s < SAT_MIN or v < VAL_MIN:
        return None

    # Red wraps around hue endpoints.
    if h <= 20 or h >= 330:
        return Color.RED

    # Yellow band.
    if 35 <= h <= 75:
        return Color.YELLOW

    # Fallback to built-in color classifier.
    detected = color_sensor.color()
    if detected in (Color.RED, Color.YELLOW):
        return detected

    return None


while True:
    now = timer.time()

    # Safety behavior: obstacle -> back up 5 cm and turn right.
    if (
        distance_sensor.distance() < OBSTACLE_MM
        and now - last_obstacle_reaction >= OBSTACLE_COOLDOWN_MS
    ):
        backup_and_turn_right()
        last_obstacle_reaction = now
        continue

    # Color behavior with cooldown to avoid repeated retriggering.
    seen = detect_block_color()
    if now - last_color_reaction >= COLOR_COOLDOWN_MS:
        if seen == Color.RED:
            nudge_left()
            last_color_reaction = now
            continue
        if seen == Color.YELLOW:
            nudge_right()
            last_color_reaction = now
            continue

    # RemoteX sends [left_lever_angle, right_lever_angle].
    l_cmd, r_cmd = radio.observe(0) or [0, 0]

    throttle = deadzone(l_cmd, DEADZONE) * GAIN * THROTTLE_SIGN
    turn = deadzone(r_cmd, DEADZONE) * GAIN * TURN_SIGN

    left_speed = int(clamp(throttle + turn, -MAX_SPEED, MAX_SPEED))
    right_speed = int(clamp(throttle - turn, -MAX_SPEED, MAX_SPEED))

    left.run(left_speed)
    right.run(right_speed)

    hub.light.on(Color.GREEN if (l_cmd or r_cmd) else Color.RED)
    wait(20)
