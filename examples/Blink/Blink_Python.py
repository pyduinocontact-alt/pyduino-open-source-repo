!python
from libs.arduino import basics, digital, combine, time

# Simple Blink using Python Builder
# This demonstrates the most basic Arduino program

setup = basics.setup()
loop = basics.loop()

# Setup: Configure LED pin
setup.add_snippet(digital.pin(13))  # pinMode(13, OUTPUT)

# Loop: Blink pattern
loop.add_snippet(digital.pin(13).out('HIGH'))
loop.add_snippet(time.delay(1000))
loop.add_snippet(digital.pin(13).out('LOW'))
loop.add_snippet(time.delay(1000))

# Generate Arduino code
out = combine.Combine()
out.add_main()
result = out.run()
