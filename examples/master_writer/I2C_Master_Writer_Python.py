!python
from libs.arduino import basics, serial, combine, headers

# I2C Master Writer
# Sends data to I2C slave device

headers.add('<Wire.h>')

setup = basics.setup()
loop = basics.loop()

# Setup
setup.add_snippet('Wire.begin();')
setup.add_snippet(serial.Serial().begin(9600))

# Loop: Send data to slave
loop.add_snippet('Wire.beginTransmission(8);')  # Address 8
loop.add_snippet('Wire.write("Hello from Master");')
loop.add_snippet('Wire.endTransmission();')
loop.add_snippet(serial.Serial().println('"Data sent to slave"'))
loop.add_snippet('delay(500);')

out = combine.Combine()
out.add_main()
result = out.run()
