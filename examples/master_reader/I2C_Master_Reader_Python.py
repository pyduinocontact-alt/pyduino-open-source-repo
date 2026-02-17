!python
from libs.arduino import basics, serial, combine, headers

# I2C Master Reader
# Receives data from I2C slave device

headers.add('<Wire.h>')

setup = basics.setup()
loop = basics.loop()

# Setup
setup.add_snippet('Wire.begin();')
setup.add_snippet(serial.Serial().begin(9600))

# Loop: Request and read data from slave
loop.add_snippet('Wire.requestFrom(8, 6);')  # Request 6 bytes from slave address 8

loop.add_snippet('while (Wire.available()) {')
loop.add_snippet('  char c = Wire.read();')
loop.add_snippet('  Serial.print(c);')
loop.add_snippet('}')

loop.add_snippet(serial.Serial().println('""'))
loop.add_snippet('delay(500);')

out = combine.Combine()
out.add_main()
result = out.run()
