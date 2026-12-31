# Optimus Prime, stage 5: program for the two-lever REMOTE
# Runs on the remote's hub with Pybricks. Left lever = port E, right lever = port F.
# How to build the remote: optimus_stage5_instructions.pdf, pages 2 to 10.
#
# Both levers              drive, move the arms, or move the body
# Arrow next to port F     become a ROBOT (stand up)     on your left
# Arrow next to port E     become a TRUCK (lie down)     on your right
#                          either arrow while he transforms = stop
# Small Bluetooth button   robot: switch the levers between WHEELS and ARMS
#                          truck: switch the levers between wheels and body
# Arrow next to F again    when he already stands: the levers move the body
# Round center button      stops this program: Optimus stops by himself
#
# Left and right are as you hold the remote, motors pointing away from you.
# The hub is upside down to you then.

from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor
from pybricks.parameters import Button, Direction, Port
from pybricks.tools import wait

# Optimus has his own channel, so your other robots don't react to this remote.
# It must be the same number in optimus_stage5_robot.py.
CHANNEL = 5

# The radio works with Pybricks 4 (BLERadio) and with older firmware.
try:
    from pybricks.messaging import BLERadio
    hub = PrimeHub()
    broadcast = BLERadio(broadcast_channel=CHANNEL).broadcast
except ImportError:
    hub = PrimeHub(broadcast_channel=CHANNEL)
    broadcast = hub.ble.broadcast

left = Motor(Port.E, Direction.COUNTERCLOCKWISE)
right = Motor(Port.F, Direction.CLOCKWISE)
# Low voltage: the motors only pull the levers softly back to the middle.
left.settings(max_voltage=2000)
right.settings(max_voltage=2000)

# The remote sends how many times each button was pressed, not the press
# itself, so a short press is never lost.
BUTTONS = (Button.RIGHT, Button.LEFT, Button.BLUETOOTH)   # robot, truck, levers
counts = [0, 0, 0]
before = ()

while True:
    left.track_target(0)
    right.track_target(0)

    pressed = hub.buttons.pressed()
    for number, button in enumerate(BUTTONS):
        if button in pressed and button not in before:
            counts[number] = (counts[number] + 1) % 100
    before = pressed

    broadcast([left.angle(), right.angle()] + counts)
    wait(10)
