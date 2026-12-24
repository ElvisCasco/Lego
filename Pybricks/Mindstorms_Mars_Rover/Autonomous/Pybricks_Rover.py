# Mars Exploration Rover for LEGO MINDSTORMS Robot Inventor (51515)
# Source: https://pybricks.com/projects/sets/mindstorms-robot-inventor/fan-inventions/exploration-rover/
# Run with Pybricks (https://code.pybricks.com) - not the official LEGO MINDSTORMS app.
#
# Copyright (c) 2018-2023 The Pybricks Authors. MIT License: see
# LICENSE_Pybricks.txt in this folder. Changed for current Pybricks firmware:
# Color.NONE instead of None in detectable_colors(), and display.icon()
# instead of display.image(). Faster driving: DRIVE_SPEED and TURN_SPEED below.
# At a rock the hub also scrolls "I've found a rock!" (ROCK_MESSAGE below).
# Rocks are red or yellow (the original used red and cyan).
#
# Ports:  A = Color sensor   B = Distance sensor
#         C = left front wheel (also swings the scan arm)   D = right front wheel
#         E = left rear wheels   F = right rear wheels

from pybricks.hubs import InventorHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor
from pybricks.parameters import Port, Direction, Icon, Color
from pybricks.tools import wait, StopWatch

# ---- Speed settings (wheel degrees per second) ----
# The original program drives at 100. The rear motors turn 2.5x faster than
# their wheels and reach their limit at about 1000 deg/s, so keep DRIVE_SPEED
# at 350 or less, or the rear wheels cannot keep up with the front ones.
DRIVE_SPEED = 250
TURN_SPEED = 200
# Backing up and turning last less at higher speed, so the rover still backs
# up and turns as far as in the original (2 seconds at speed 100).
BACKUP_TIME = 2000 * 100 // DRIVE_SPEED
TURN_TIME = 2000 * 100 // TURN_SPEED

# Scrolled on the hub display when the rover finds a rock, while the arm scans.
ROCK_MESSAGE = "I've found a rock!"
TEXT_ON, TEXT_OFF = 200, 30   # ms each letter is shown, and the gap between letters


class ExplorationRover():
    """Control the Mars Exploration Rover."""

    # In this robot, we want to detect red and yellow "mars rocks".
    ROCK_COLORS = (Color.RED, Color.YELLOW)

    # These are the gears between the motor and the rear wheels.
    REAR_GEARS = (8, 24, 12, 20)

    # An animation of heart icons of varying brightness, giving a heart beat.
    HEART_BEAT = [Icon.HEART * i/100 for i in list(range(0, 100, 4)) + list(range(100, 0, -4))]

    def __init__(self):
        # Initialize each motor with the correct direction and gearing.
        self.left_rear_wheels = Motor(Port.E, Direction.CLOCKWISE, self.REAR_GEARS)
        self.right_rear_wheels = Motor(Port.F, Direction.COUNTERCLOCKWISE, self.REAR_GEARS)
        self.left_front_wheel = Motor(Port.C, Direction.COUNTERCLOCKWISE, None)
        self.right_front_wheel = Motor(Port.D, Direction.CLOCKWISE, None)

        # Initialize sensors, named after the Perseverance Mars Rover instruments.
        self.mast_cam = UltrasonicSensor(Port.B)
        self.sherloc = ColorSensor(Port.A)

        # Initialize the hub and start the animation
        self.hub = InventorHub()
        self.hub.display.animate(self.HEART_BEAT, 30)

    def calibrate(self):
        # First, measure the color of the floor. This makes it easy to explicitly
        # ignore the floor later. This is useful if your floor has a wood color,
        # which can appear red or yellow to the sensor.
        self.floor_color = self.sherloc.hsv()

        # Set up all the colors we want to distinguish, including no color at all.
        self.sherloc.detectable_colors(self.ROCK_COLORS + (self.floor_color, Color.NONE))

    def drive(self, speed, steering, time=None):
        # Drive the robot at a given speed and steering for a given amount of time.
        # Speed and steering is expressed as degrees per second of the wheels.
        self.left_rear_wheels.run(speed + steering)
        self.left_front_wheel.run(speed + steering)
        self.right_rear_wheels.run(speed - steering)
        self.right_front_wheel.run(speed - steering)

        # If the user specified a time, wait for this duration and then stop.
        if time is not None:
            wait(time)
            self.stop()

    def stop(self):
        # Stops all the wheels.
        self.left_rear_wheels.stop()
        self.left_front_wheel.stop()
        self.right_rear_wheels.stop()
        self.right_front_wheel.stop()

    def scan_rock(self, time):
        # Stops the robot and moves the scan arm.
        self.stop()
        self.left_front_wheel.run(100)
        watch = StopWatch()

        # Tell everyone: beep and scroll the message while the arm swings.
        self.hub.speaker.beep()
        self.hub.display.text(ROCK_MESSAGE, TEXT_ON, TEXT_OFF)

        # For the rest of the given duration, scan for rocks.
        while watch.time() < time:

            # If a rock color is detected, display it and make a sound.
            if self.sherloc.color() in self.ROCK_COLORS:
                self.hub.display.icon(Icon.CIRCLE)
                self.hub.speaker.beep()
            else:
                self.hub.display.off()

            wait(10)

        # Turn the arm motor and restore the heartbeat animation again.
        self.hub.display.animate(self.HEART_BEAT, 30)
        self.left_front_wheel.stop()


# The main program starts here. First, initialize the robot.
rover = ExplorationRover()

# Make sure the sensor is at the lowest point and pointing at the floor for
# correct calibration. Then this will calibrate for the floor color.
rover.calibrate()

# Drive around while watching out for colored rocks and obstacles.
while True:
    # Start driving.
    rover.drive(speed=DRIVE_SPEED, steering=0)

    # Wait until we see a rock or another obstacle.
    while rover.sherloc.color() not in rover.ROCK_COLORS and rover.mast_cam.distance() > 500:
        wait(10)

    # If it's a rock, scan it.
    if rover.sherloc.color() in rover.ROCK_COLORS:
        rover.scan_rock(time=5000)

    # Back up.
    rover.drive(speed=-DRIVE_SPEED, steering=0, time=BACKUP_TIME)

    # Turn around.
    rover.drive(speed=0, steering=TURN_SPEED, time=TURN_TIME)
