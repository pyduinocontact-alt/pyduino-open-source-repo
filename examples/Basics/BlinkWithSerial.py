!python
from libs.arduino import basics, digital, serial, combine, time

# This is an example of PyDuino's Python Builder Mode
# Instead of writing Arduino code directly, we use Python to generate it!

# Create setup and loop containers
setup = basics.setup()
loop = basics.loop()

# Setup: Initialize serial communication and LED pin
setup.add_snippet(serial.Serial().begin(9600))
setup.add_snippet(digital.pin(13))  # Sets pinMode(13, OUTPUT)

# Loop: Blink LED and print to serial
loop.add_snippet(digital.pin(13).out('HIGH'))
loop.add_snippet(serial.Serial().println('"LED ON"'))
loop.add_snippet(time.delay(1000))

loop.add_snippet(digital.pin(13).out('LOW'))
loop.add_snippet(serial.Serial().println('"LED OFF"'))
loop.add_snippet(time.delay(1000))

# Combine everything into Arduino code
out = combine.Combine()
out.add_main()
result = out.run()
