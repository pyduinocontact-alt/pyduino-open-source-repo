!python
from libs.arduino import basics, serial, combine, time

# Serial Echo - reads from serial and echoes back
# Demonstrates serial communication

setup = basics.setup()
loop = basics.loop()

# Setup
setup.add_snippet(serial.Serial().begin(9600))
setup.add_snippet(serial.Serial().println('"Serial Echo Ready"'))

# Loop: Echo incoming data
loop.add_snippet('if (Serial.available() > 0) {')
loop.add_snippet(serial.Serial().read('incomingByte'))
loop.add_snippet(serial.Serial().print('"You sent: "'))
loop.add_snippet(serial.Serial().println('incomingByte'))
loop.add_snippet('}')

out = combine.Combine()
out.add_main()
result = out.run()
