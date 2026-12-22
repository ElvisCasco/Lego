# The Sensors - Part 1 - LEGO MINDSTORMS Robot Inventor "Getting Started" lesson,
# rewritten for the LEGO SPIKE App 3 (Python).
# Original mission: "Getting Started - The Sensors - Part 1" (Color Sensor).
#
# Blocks:  when color is [red] (color sensor; the lesson uses port A)
#          set Center Button light to [green]
# In the first step of the lesson the light colour is red; the lesson then
# changes it to green, which is the finished program used here.
# Press the hub's center button to stop.

from hub import port, light, light_matrix
import color
import device
import color_sensor
import runloop

LESSON_PORT = port.A          # the lesson uses A; any port works
COLOR_SENSOR = None           # set at start by find_port()
TRIGGER_COLOR = color.RED      # "when color is red"
LIGHT_COLOR = color.GREEN      # step A of the lesson used color.RED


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


async def when_color_is_red():
    # The event block starts its stack each time the sensor starts seeing red.
    while True:
        await runloop.until(lambda: color_sensor.color(COLOR_SENSOR) == TRIGGER_COLOR)
        light.color(light.POWER, LIGHT_COLOR)
        # Wait until red is gone before the event can fire again.
        await runloop.until(lambda: color_sensor.color(COLOR_SENSOR) != TRIGGER_COLOR)


async def main():
    global COLOR_SENSOR
    COLOR_SENSOR = find_port(COLOR_SENSOR_ID, LESSON_PORT)
    if COLOR_SENSOR is None:
        await no_part("color sensor")
        return
    print("Color sensor on port " + port_name(COLOR_SENSOR))
    await when_color_is_red()


runloop.run(main())
