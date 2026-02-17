!python
from libs.arduino import basics, eeprom, serial, combine, headers

# EEPROM Read Example
# Demonstrates reading data from EEPROM memory

headers.add('<EEPROM.h>')

setup = basics.setup()
loop = basics.loop()

# Setup
setup.add_snippet(serial.Serial().begin(9600))
setup.add_snippet(serial.Serial().println('"Reading EEPROM..."'))

# Loop: Read and display EEPROM contents
loop.add_snippet('for (int address = 0; address < 10; address++) {')
loop.add_snippet(eeprom.read('address', 'value'))
loop.add_snippet(serial.Serial().print('"Address "'))
loop.add_snippet(serial.Serial().print('address'))
loop.add_snippet(serial.Serial().print('": "'))
loop.add_snippet(serial.Serial().println('value'))
loop.add_snippet('}')

loop.add_snippet('while(1);')  # Stop after one iteration

out = combine.Combine()
out.add_main()
result = out.run()
