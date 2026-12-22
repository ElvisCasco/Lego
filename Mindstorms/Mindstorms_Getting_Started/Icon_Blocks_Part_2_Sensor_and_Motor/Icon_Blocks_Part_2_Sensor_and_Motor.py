# Icon Blocks - Part 2 (Sensor and Motor) - LEGO MINDSTORMS Robot Inventor
# "Getting Started" lesson, rewritten for the LEGO SPIKE App 3 (Python).
# Original mission: "Getting Started - Icon Blocks - Part 2".
#
# Icon blocks:  when distance sensor sees something closer than 20 %
#               run motors clockwise 1 rotation
#               run motors counterclockwise 1 rotation
# Icon blocks have no port choice: the event uses the distance sensor and the
# motor blocks run ALL motors on the hub. The lesson uses the distance sensor
# on port A and one motor on port B, but any ports work: the program finds them.
# Press the hub's center button to stop.

from hub import port, light_matrix
import device
import motor
import distance_sensor
import runloop

LESSON_PORT = port.A          # the lesson puts the sensor on A; any port works
DISTANCE_SENSOR = None        # set at start by find_port()

DISTANCE_PCT = 20                               # slider value: % of 200 cm
DISTANCE_MM = DISTANCE_PCT * 2000 // 100        # 20 % = 40 cm = 400 mm
ROTATIONS = 1

# Robot Inventor motor blocks run at 75 % unless a speed is set.
MOTOR_SPEED_PCT = 75


# ---------- find the part on any port ----------
# Robot Inventor found the sensor on whichever port it was plugged into;
# this does the same. device.id() tells what is plugged into a port and
# raises OSError (ENODEV) when the port is empty.
ALL_PORTS = [(port.A, "A"), (port.B, "B"), (port.C, "C"),
             (port.D, "D"), (port.E, "E"), (port.F, "F")]
COLOR_SENSOR_ID = 61
DISTANCE_SENSOR_ID = 62
MOTOR_IDS = (48, 49, 65, 75, 76)    # medium, large and small angular motors


def device_id(p):
    try:
        return device.id(p)
    except OSError:
        return None                 # nothing on this port


def find_port(wanted_id, preferred):
    # The port the lesson uses comes first, then all the others.
    order = [preferred] + [p for p, _ in ALL_PORTS if p != preferred]
    for p in order:
        if device_id(p) == wanted_id:
            return p
    return None


def port_name(p):
    for q, name in ALL_PORTS:
        if q == p:
            return name
    return "?"


async def no_part(what):
    # Nothing found: say so on the hub instead of stopping with an error.
    print("No " + what + " found on ports A-F.")
    await light_matrix.write("No " + what)


def speed(pct):
    # Block speed in % -> motor velocity in degrees per second.
    return int(max(-1100, min(1100, pct * 11)))


def connected_motors():
    # "All motors": every port that has a motor plugged in.
    return [p for p, _ in ALL_PORTS if device_id(p) in MOTOR_IDS]


async def run_all_motors(rotations, direction):
    # direction 1 = clockwise, -1 = counterclockwise. All motors turn together.
    degrees = int(rotations * 360)
    moves = [motor.run_for_degrees(p, degrees, direction * speed(MOTOR_SPEED_PCT))
             for p in connected_motors()]
    for m in moves:
        await m


def is_closer():
    d = distance_sensor.distance(DISTANCE_SENSOR)
    return d != -1 and d < DISTANCE_MM          # -1 = nothing seen


async def when_distance_sensor():
    while True:
        await runloop.until(is_closer)
        await run_all_motors(ROTATIONS, 1)
        await run_all_motors(ROTATIONS, -1)
        # The event fires again only after the hand has moved away and come back.
        await runloop.until(lambda: not is_closer())


async def main():
    global DISTANCE_SENSOR
    DISTANCE_SENSOR = find_port(DISTANCE_SENSOR_ID, LESSON_PORT)
    if DISTANCE_SENSOR is None:
        await no_part("distance sensor")
        return
    print("Distance sensor on port " + port_name(DISTANCE_SENSOR))
    motors = connected_motors()
    if not motors:
        await no_part("motor")
        return
    print("Motors on ports " + ", ".join(port_name(p) for p in motors))
    await when_distance_sensor()


runloop.run(main())
