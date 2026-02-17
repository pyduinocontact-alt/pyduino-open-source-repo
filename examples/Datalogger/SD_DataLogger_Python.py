!python
from libs.arduino import basics, sd, serial, analog, combine, time, headers

# SD Card Data Logger
# Logs sensor data to SD card

headers.add('<SD.h>')
headers.add('<SPI.h>')

setup = basics.setup()
loop = basics.loop()

# Setup
setup.add_snippet(serial.Serial().begin(9600))
setup.add_snippet(sd.SD().begin(4))  # CS pin 4
setup.add_snippet(serial.Serial().println('"SD Card Data Logger Ready"'))

# Loop: Read sensor and log to SD
loop.add_snippet(analog.pin(0).read('sensorValue'))

loop.add_snippet(sd.SD().open('datalog.txt'))
loop.add_snippet('dataFile.print(millis());')
loop.add_snippet('dataFile.print(",");')
loop.add_snippet('dataFile.println(sensorValue);')
loop.add_snippet(sd.SD().close())

loop.add_snippet(serial.Serial().print('"Logged: "'))
loop.add_snippet(serial.Serial().println('sensorValue'))

loop.add_snippet(time.delay(1000))

out = combine.Combine()
out.add_main()
result = out.run()
