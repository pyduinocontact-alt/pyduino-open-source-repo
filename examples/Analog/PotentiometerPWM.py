!python
from libs.arduino import basics, analog, serial, combine, time

# Example: Read potentiometer and control LED brightness with PWM

setup = basics.setup()
loop = basics.loop()

# Setup
setup.add_snippet(serial.Serial().begin(9600))

# Loop: Read analog input and write to PWM output
loop.add_snippet(analog.pin(0).read('sensorValue'))  # Read potentiometer on A0
loop.add_snippet(analog.pin(9).write('sensorValue / 4'))  # Write PWM to pin 9 (divide by 4 to scale from 0-1023 to 0-255)

loop.add_snippet(serial.Serial().print('"Sensor: "'))
loop.add_snippet(serial.Serial().println('sensorValue'))

loop.add_snippet(time.delay(100))

# Generate final Arduino code
out = combine.Combine()
out.add_main()
result = out.run()
