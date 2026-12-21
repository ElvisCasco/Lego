from pybricks.hubs import PrimeHub
from pybricks.messaging import BLERadio
from pybricks.parameters import Color
from pybricks.parameters import Axis, Direction, Port
from pybricks.pupdevices import Motor
from pybricks.tools import wait

# RemoteX hub: two motors act as spring-loaded control levers.
# Twist each lever to command left/right track speed.
hub = PrimeHub(top_side=Axis.Z, front_side=Axis.X)
radio = BLERadio(0, [])
left_lever = Motor(Port.E, Direction.CLOCKWISE)
right_lever = Motor(Port.F, Direction.COUNTERCLOCKWISE)

# Keep the levers soft and easy to twist by hand.
left_lever.settings(max_voltage=2000)
right_lever.settings(max_voltage=2000)

while True:
    # Pull both levers back toward center and broadcast their current angle.
    left_lever.track_target(0)
    right_lever.track_target(0)
    radio.broadcast([left_lever.angle(), right_lever.angle()])
    hub.light.on(Color.BLUE)
    wait(20)
