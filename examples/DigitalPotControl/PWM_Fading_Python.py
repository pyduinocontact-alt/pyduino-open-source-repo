!python
from libs.arduino import basics, analog, combine, time

# Digital Potentiometer Control using PWM
# Demonstrates analogWrite for PWM output

setup = basics.setup()
loop = basics.loop()

# Loop: Fade LED from 0 to 255
loop.add_snippet('for (int brightness = 0; brightness <= 255; brightness++) {')
loop.add_snippet(analog.pin(9).write('brightness'))
loop.add_snippet(time.delay(5))
loop.add_snippet('}')

loop.add_snippet('for (int brightness = 255; brightness >= 0; brightness--) {')
loop.add_snippet(analog.pin(9).write('brightness'))
loop.add_snippet(time.delay(5))
loop.add_snippet('}')

out = combine.Combine()
out.add_main()
result = out.run()
