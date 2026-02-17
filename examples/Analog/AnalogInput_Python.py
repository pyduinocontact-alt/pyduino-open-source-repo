!python
from libs.arduino import basics, analog, digital, combine, time

# Analog input to digital output
# Read potentiometer and control LED

setup = basics.setup()
loop = basics.loop()

# Setup: Configure pins
setup.add_snippet(digital.pin(13))  # LED output

# Loop: Read analog, control LED based on threshold
loop.add_snippet(analog.pin(0).read('sensorValue'))
loop.add_snippet('if (sensorValue > 512) {')
loop.add_snippet(digital.pin(13).out('HIGH'))
loop.add_snippet('} else {')
loop.add_snippet(digital.pin(13).out('LOW'))
loop.add_snippet('}')
loop.add_snippet(time.delay(100))

out = combine.Combine()
out.add_main()
result = out.run()
