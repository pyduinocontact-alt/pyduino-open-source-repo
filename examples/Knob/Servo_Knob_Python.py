!python
from libs.arduino import basics, servo, analog, combine, headers

# Servo controlled by Knob (Potentiometer)
# Maps analog input to servo position

headers.add('<Servo.h>')

setup = basics.setup()
loop = basics.loop()

# Setup
setup.add_snippet(servo.Servo(9).attach())

# Loop: Read potentiometer and control servo
loop.add_snippet(analog.pin(0).read('potValue'))
loop.add_snippet(math.map('potValue', 0, 1023, 0, 180, 'angle'))
loop.add_snippet(servo.Servo(9).write('angle'))
loop.add_snippet('delay(15);')

out = combine.Combine()
out.add_main()
result = out.run()
