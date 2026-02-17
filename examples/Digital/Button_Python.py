!python
from libs.arduino import basics, digital, combine, time

# Button controlled LED
# Demonstrates digital input and output

setup = basics.setup()
loop = basics.loop()

# Setup
setup.add_snippet(digital.pin(13))  # LED output
setup.add_snippet('pinMode(2, INPUT);')  # Button input

# Loop: Read button and control LED
loop.add_snippet(digital.pin(2).read('buttonState'))
loop.add_snippet('if (buttonState == HIGH) {')
loop.add_snippet(digital.pin(13).out('HIGH'))
loop.add_snippet('} else {')
loop.add_snippet(digital.pin(13).out('LOW'))
loop.add_snippet('}')

out = combine.Combine()
out.add_main()
result = out.run()
