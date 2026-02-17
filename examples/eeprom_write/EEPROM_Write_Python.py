!python
from libs.arduino import basics, eeprom, serial, combine, time, headers

# EEPROM Write Example
# Demonstrates writing data to EEPROM memory

headers.add('<EEPROM.h>')

setup = basics.setup()
loop = basics.loop()

# Setup: Write values to EEPROM
setup.add_snippet(serial.Serial().begin(9600))
setup.add_snippet(serial.Serial().println('"Writing to EEPROM..."'))

setup.add_snippet(eeprom.write(0, 123))  # Write value 123 to address 0
setup.add_snippet(eeprom.write(1, 45))   # Write value 45 to address 1
setup.add_snippet(eeprom.write(2, 67))   # Write value 67 to address 2

setup.add_snippet(serial.Serial().println('"EEPROM write complete!"'))

# Loop: Read back values
loop.add_snippet(eeprom.read(0, 'value0'))
loop.add_snippet(eeprom.read(1, 'value1'))
loop.add_snippet(eeprom.read(2, 'value2'))

loop.add_snippet(serial.Serial().print('"Address 0: "'))
loop.add_snippet(serial.Serial().println('value0'))
loop.add_snippet(serial.Serial().print('"Address 1: "'))
loop.add_snippet(serial.Serial().println('value1'))
loop.add_snippet(serial.Serial().print('"Address 2: "'))
loop.add_snippet(serial.Serial().println('value2'))

loop.add_snippet(time.delay(2000))

out = combine.Combine()
out.add_main()
result = out.run()
