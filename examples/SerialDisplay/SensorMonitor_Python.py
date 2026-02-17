!python
from libs.arduino import basics, serial, analog, combine, time

# Serial Display - Send sensor data over serial
# Useful for monitoring and debugging

setup = basics.setup()
loop = basics.loop()

# Setup
setup.add_snippet(serial.Serial().begin(9600))
setup.add_snippet(serial.Serial().println('"Sensor Monitor Started"'))

# Loop: Read and display sensor values
loop.add_snippet(analog.pin(0).read('sensor1'))
loop.add_snippet(analog.pin(1).read('sensor2'))

loop.add_snippet(serial.Serial().print('"A0: "'))
loop.add_snippet(serial.Serial().print('sensor1'))
loop.add_snippet(serial.Serial().print('" | A1: "'))
loop.add_snippet(serial.Serial().println('sensor2'))

loop.add_snippet(time.delay(500))

out = combine.Combine()
out.add_main()
result = out.run()
