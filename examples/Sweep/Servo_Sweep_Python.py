!python
from libs.arduino import basics, servo, combine, time, headers

# Servo Sweep Example
# Sweeps servo from 0 to 180 degrees

headers.add('<Servo.h>')

setup = basics.setup()
loop = basics.loop()

# Setup
setup.add_snippet(servo.Servo(9).attach())

# Loop: Sweep servo
loop.add_snippet('for (int pos = 0; pos <= 180; pos++) {')
loop.add_snippet(servo.Servo(9).write('pos'))
loop.add_snippet(time.delay(15))
loop.add_snippet('}')

loop.add_snippet('for (int pos = 180; pos >= 0; pos--) {')
loop.add_snippet(servo.Servo(9).write('pos'))
loop.add_snippet(time.delay(15))
loop.add_snippet('}')

out = combine.Combine()
out.add_main()
result = out.run()
