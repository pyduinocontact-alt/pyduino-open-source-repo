!python
from libs.arduino import basics, combine, headers

# Stepper Motor - Speed Control
# Demonstrates variable speed control

headers.add('<Stepper.h>')

setup = basics.setup()
loop = basics.loop()

# Setup
setup.add_snippet('const int stepsPerRevolution = 200;')
setup.add_snippet('Stepper myStepper(stepsPerRevolution, 8, 9, 10, 11);')

# Loop: Vary speed
loop.add_snippet('for (int speed = 10; speed <= 100; speed += 10) {')
loop.add_snippet('  myStepper.setSpeed(speed);')
loop.add_snippet('  myStepper.step(stepsPerRevolution / 4);')
loop.add_snippet('  delay(500);')
loop.add_snippet('}')

out = combine.Combine()
out.add_main()
result = out.run()
