!python
from libs.arduino import basics, serial, combine, time, headers

# Barometric Pressure Sensor (BMP180/BMP280)
# Reads pressure and temperature data

headers.add('<Wire.h>')
headers.add('<Adafruit_BMP085.h>')

setup = basics.setup()
loop = basics.loop()

# Setup
setup.add_snippet('Adafruit_BMP085 bmp;')
setup.add_snippet(serial.Serial().begin(9600))
setup.add_snippet('if (!bmp.begin()) {')
setup.add_snippet('  Serial.println("BMP sensor not found!");')
setup.add_snippet('  while (1) {}')
setup.add_snippet('}')
setup.add_snippet(serial.Serial().println('"BMP Sensor Ready"'))

# Loop: Read and display sensor data
loop.add_snippet('float temperature = bmp.readTemperature();')
loop.add_snippet('float pressure = bmp.readPressure();')
loop.add_snippet('float altitude = bmp.readAltitude();')

loop.add_snippet(serial.Serial().print('"Temperature: "'))
loop.add_snippet('Serial.print(temperature);')
loop.add_snippet(serial.Serial().println('" C"'))

loop.add_snippet(serial.Serial().print('"Pressure: "'))
loop.add_snippet('Serial.print(pressure);')
loop.add_snippet(serial.Serial().println('" Pa"'))

loop.add_snippet(serial.Serial().print('"Altitude: "'))
loop.add_snippet('Serial.print(altitude);')
loop.add_snippet(serial.Serial().println('" m"'))

loop.add_snippet(serial.Serial().println('""'))
loop.add_snippet(time.delay(2000))

out = combine.Combine()
out.add_main()
result = out.run()
