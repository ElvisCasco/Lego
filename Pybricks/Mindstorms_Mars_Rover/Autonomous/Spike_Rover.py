# Mars Exploration Rover for the LEGO SPIKE app, Python editor (SPIKE 3).
# Ported from the Pybricks version (Pybricks_Rover.py), same build and ports:
#
# Ports:  A = Color sensor   B = Distance sensor
#         C = left front wheel (also swings the scan arm)   D = right front wheel
#         E = left rear wheels   F = right rear wheels

from hub import port, light_matrix, sound
import motor
import color_sensor
import distance_sensor
import color
import runloop
import time

# Colors of the "mars rocks" we want to detect. Cyan/teal reads as AZURE or TURQUOISE.
ROCK_COLORS = [color.RED, color.AZURE, color.TURQUOISE]

# The rear motors drive their wheels through one meshed gear train: 8 > 24 > 12 > 20.
# The middle gears only pass the motion on, so the ratio is 20 / 8 = 2.5.
# Pybricks corrected for this automatically; here the rear motors must spin
# 2.5x faster than the front ones so all wheels roll at the same speed.
REAR_GEAR_RATIO = 20 / 8

DRIVE_SPEED = 100        # wheel speed in degrees per second (rear motors run 2.5x this)
OBSTACLE_DISTANCE = 500  # stop when an obstacle is closer than this (mm)

# Motor mounting directions, from the original program:
# +1 = clockwise is forward, -1 = counterclockwise is forward.
LEFT_FRONT = -1
RIGHT_FRONT = 1
LEFT_REAR = 1
RIGHT_REAR = -1


def drive(speed, steering):
    # Speed and steering are in degrees per second of the wheels, like the original.
    left = speed + steering
    right = speed - steering
    motor.run(port.C, LEFT_FRONT * left)
    motor.run(port.D, RIGHT_FRONT * right)
    motor.run(port.E, LEFT_REAR * round(left * REAR_GEAR_RATIO))
    motor.run(port.F, RIGHT_REAR * round(right * REAR_GEAR_RATIO))


def stop():
    for p in (port.C, port.D, port.E, port.F):
        motor.stop(p)


async def drive_for(speed, steering, ms):
    drive(speed, steering)
    await runloop.sleep_ms(ms)
    stop()


def sees_rock():
    return color_sensor.color(port.A) in ROCK_COLORS


def sees_obstacle():
    # distance() returns -1 when nothing is in range.
    d = distance_sensor.distance(port.B)
    return 0 <= d < OBSTACLE_DISTANCE


async def scan_rock(ms):
    # Stop the rover, then turn the left front motor to swing the scan arm.
    stop()
    motor.run(port.C, LEFT_FRONT * 100)

    start = time.ticks_ms()
    while time.ticks_diff(time.ticks_ms(), start) < ms:
        # If a rock color is detected, display it and make a sound.
        if sees_rock():
            light_matrix.show_image(light_matrix.IMAGE_DIAMOND)
            await sound.beep(440, 100, 100)
        else:
            light_matrix.clear()

        await runloop.sleep_ms(10)

    # Stop the arm motor and show the heart again.
    motor.stop(port.C)
    light_matrix.show_image(light_matrix.IMAGE_HEART)


async def main():
    light_matrix.show_image(light_matrix.IMAGE_HEART)

    # Calibrate: make sure the color sensor is pointing at the floor when you start.
    floor_color = color_sensor.color(port.A)

    # Don't start if the floor itself reads as red: the red ball couldn't be told apart.
    if floor_color == color.RED:
        await light_matrix.write("FLOOR RED")
        return

    # If the floor looks like another rock color, stop treating that color as a rock.
    if floor_color in ROCK_COLORS:
        ROCK_COLORS.remove(floor_color)

    # Drive around while watching out for colored rocks and obstacles.
    while True:
        drive(DRIVE_SPEED, 0)

        # Wait until we see a rock or another obstacle.
        seen = color_sensor.color(port.A)
        while seen not in ROCK_COLORS and not sees_obstacle():
            await runloop.sleep_ms(10)
            seen = color_sensor.color(port.A)

        # If it's the red ball, stop all wheels, smile and announce the find.
        if seen == color.RED:
            stop()
            light_matrix.show_image(light_matrix.IMAGE_HAPPY)
            await sound.beep(523, 200, 100)
            await sound.beep(659, 200, 100)
            await sound.beep(784, 400, 100)
            await light_matrix.write("I've found a rock!")

            # Keep smiling until the program is stopped.
            light_matrix.show_image(light_matrix.IMAGE_HAPPY)
            while True:
                await runloop.sleep_ms(1000)

        # If it's another rock, scan it.
        if seen in ROCK_COLORS:
            await scan_rock(5000)

        # Back up.
        await drive_for(-DRIVE_SPEED, 0, 2000)

        # Turn around.
        await drive_for(0, DRIVE_SPEED, 2000)


runloop.run(main())
