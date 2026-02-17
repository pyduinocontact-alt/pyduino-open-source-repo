!python
from libs.arduino import basics, sd, serial, combine, headers

# Read/Write SD Card
# Demonstrates reading and writing files

headers.add('<SD.h>')
headers.add('<SPI.h>')

setup = basics.setup()
loop = basics.loop()

# Setup: Write to file
setup.add_snippet(serial.Serial().begin(9600))
setup.add_snippet(sd.SD().begin(4))

setup.add_snippet(sd.SD().open('test.txt'))
setup.add_snippet('myFile.println("Testing 1, 2, 3.");')
setup.add_snippet(sd.SD().close())
setup.add_snippet(serial.Serial().println('"Write complete"'))

# Read from file
setup.add_snippet(sd.SD().open('test.txt'))
setup.add_snippet('if (myFile) {')
setup.add_snippet('  while (myFile.available()) {')
setup.add_snippet('    Serial.write(myFile.read());')
setup.add_snippet('  }')
setup.add_snippet(sd.SD().close())
setup.add_snippet('} else {')
setup.add_snippet('  Serial.println("Error opening file");')
setup.add_snippet('}')

# Loop: Empty
loop.add_snippet('// File operations complete')

out = combine.Combine()
out.add_main()
result = out.run()
