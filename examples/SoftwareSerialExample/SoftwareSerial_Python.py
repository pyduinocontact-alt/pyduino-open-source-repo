!python
from libs.arduino import basics, combine, time, headers

# Software Serial Example
# Demonstrates using SoftwareSerial for extra serial ports

headers.add('<SoftwareSerial.h>')

setup = basics.setup()
loop = basics.loop()

# Setup
setup.add_snippet('SoftwareSerial mySerial(10, 11);')  # RX, TX
setup.add_snippet('Serial.begin(9600);')
setup.add_snippet('mySerial.begin(4800);')
setup.add_snippet('Serial.println("Software Serial Ready");')

# Loop: Echo between hardware and software serial
loop.add_snippet('if (mySerial.available()) {')
loop.add_snippet('  char c = mySerial.read();')
loop.add_snippet('  Serial.write(c);')
loop.add_snippet('}')

loop.add_snippet('if (Serial.available()) {')
loop.add_snippet('  char c = Serial.read();')
loop.add_snippet('  mySerial.write(c);')
loop.add_snippet('}')

out = combine.Combine()
out.add_main()
result = out.run()
