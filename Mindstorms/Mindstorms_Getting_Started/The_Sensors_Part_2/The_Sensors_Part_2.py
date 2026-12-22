# The Sensors - Part 2 - LEGO MINDSTORMS Robot Inventor "Getting Started" lesson,
# rewritten for the LEGO SPIKE App 3 (Python).
# Original mission: "Getting Started - The Sensors - Part 2" (Distance Sensor).
#
# Blocks:  when distance is closer than 8 % (distance sensor; the lesson uses port A)
#          light up distance sensor [A] with all four lights at 100 %
# Robot Inventor distance % = percent of 200 cm, so 8 % = 16 cm.
# Press the hub's center button to stop.

from hub import port, light_matrix
import device
import distance_sensor
import runloop

LESSON_PORT = port.A          # the lesson uses A; any port works
DISTANCE_SENSOR = None        # set at start by find_port()
DISTANCE_PCT = 8                                # "closer than 8 %"
DISTANCE_MM = DISTANCE_PCT * 2000 // 100        # 160 mm
# The four distance sensor lights, 0-100. Use 0 to turn a light off
# (the last steps of the lesson ask you to try that).
LIGHTS = [100, 100, 100, 100]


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


def is_closer():
    d = distance_sensor.distance(DISTANCE_SENSOR)
    return d != -1 and d < DISTANCE_MM          # -1 = nothing seen


async def when_distance_closer():
    # The event fires each time something comes closer than the limit.
    while True:
        await runloop.until(is_closer)
        distance_sensor.show(DISTANCE_SENSOR, LIGHTS)
        await runloop.until(lambda: not is_closer())


async def main():
    global DISTANCE_SENSOR
    DISTANCE_SENSOR = find_port(DISTANCE_SENSOR_ID, LESSON_PORT)
    if DISTANCE_SENSOR is None:
        await no_part("distance sensor")
        return
    print("Distance sensor on port " + port_name(DISTANCE_SENSOR))
    await when_distance_closer()


runloop.run(main())
