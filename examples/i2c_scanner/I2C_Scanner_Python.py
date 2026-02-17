!python
from libs.arduino import basics, serial, combine, time, headers

# I2C Scanner
# Scans for I2C devices and displays their addresses

headers.add('<Wire.h>')

setup = basics.setup()
loop = basics.loop()

# Setup
setup.add_snippet('Wire.begin();')
setup.add_snippet(serial.Serial().begin(9600))
setup.add_snippet(serial.Serial().println('"I2C Scanner"'))

# Loop: Scan I2C bus
loop.add_snippet(serial.Serial().println('"Scanning..."'))
loop.add_snippet('byte count = 0;')

loop.add_snippet('for (byte i = 8; i < 120; i++) {')
loop.add_snippet('  Wire.beginTransmission(i);')
loop.add_snippet('  if (Wire.endTransmission() == 0) {')
loop.add_snippet('    Serial.print("Found device at 0x");')
loop.add_snippet('    Serial.println(i, HEX);')
loop.add_snippet('    count++;')
loop.add_snippet('  }')
loop.add_snippet('}')

loop.add_snippet('Serial.print("Found ");')
loop.add_snippet('Serial.print(count);')
loop.add_snippet('Serial.println(" device(s)");')
loop.add_snippet(time.delay(5000))

out = combine.Combine()
out.add_main()
result = out.run()
