# Lever remote for the Mars Exploration Rover (Pybricks).
# Works like the StarterBot remote (starterbot_remote_RemoteX.py): the same
# build and the same messages, so either program can be used.
# Build the remote from exploration_rover_remote_building_instructions.pdf (in this folder).
#
# Hardware: a SECOND hub (SPIKE Prime or MINDSTORMS) with two motors used as levers.
#   Port E = left lever  -> forward / reverse
#   Port F = right lever -> steering
# Let go of a lever and its motor pulls it back to the middle (stop).
#
# Run with Pybricks (https://code.pybricks.com), NOT the LEGO app: hub-to-hub
# broadcasting only exists in Pybricks. Start the rover program first
# (rover_rx.py), then this program. The hub light turns blue while it sends.
# The two hubs talk on broadcast channel 0.
#
# If starting this program gives an error on a MINDSTORMS hub, change PrimeHub
# to InventorHub in the import line and in the line that creates the hub.

from pybricks.pupdevices import Motor
from pybricks.parameters import Axis, Color, Direction, Port
from pybricks.hubs import PrimeHub
from pybricks.tools import wait

# Set up all devices. PrimeHub also works on the MINDSTORMS (Inventor) hub.
# The radio works with Pybricks 4 (BLERadio) and with older firmware.
try:
    from pybricks.messaging import BLERadio
    hub = PrimeHub(top_side=Axis.Z, front_side=Axis.X)
    broadcast = BLERadio(broadcast_channel=0).broadcast
except ImportError:
    hub = PrimeHub(top_side=Axis.Z, front_side=Axis.X, broadcast_channel=0)
    broadcast = hub.ble.broadcast
left = Motor(Port.E, Direction.CLOCKWISE)
right = Motor(Port.F, Direction.COUNTERCLOCKWISE)

# Angle 0 (= stop) is each motor's built-in zero mark, which the building
# instructions line up with the lever pointing straight up.

# Low voltage = a gentle spring that pulls the levers back to the middle
# but is easy to push against.
left.settings(max_voltage=2000)
right.settings(max_voltage=2000)

while True:
    left.track_target(0)
    right.track_target(0)
    broadcast([left.angle(), right.angle()])
    hub.light.on(Color.BLUE)
    wait(20)
