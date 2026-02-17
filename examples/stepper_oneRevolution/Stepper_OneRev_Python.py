!python
from libs.arduino import basics, combine, time, headers

# Stepper Motor - One Revolution
# Rotates stepper motor exactly one revolution

headers.add('<Stepper.h>')

setup = basics.setup()
loop = basics.loop()

# Add stepper initialization
setup.add_snippet('const int stepsPerRevolution = 200;')
setup.add_snippet('Stepper myStepper(stepsPerRevolution, 8, 9, 10, 11);')
setup.add_snippet('myStepper.setSpeed(60);')

# Loop: One revolution forward, one back
loop.add_snippet('myStepper.step(stepsPerRevolution);')
loop.add_snippet(time.delay(1000))

loop.add_snippet('myStepper.step(-stepsPerRevolution);')
loop.add_snippet(time.delay(1000))

out = combine.Combine()
out.add_main()
result = out.run()
