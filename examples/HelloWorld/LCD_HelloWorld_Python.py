!python
from libs.arduino import basics, lcd, combine, time, headers

# LCD Hello World
# Displays text on 16x2 LCD display

headers.add('<LiquidCrystal.h>')

setup = basics.setup()
loop = basics.loop()

# Setup
setup.add_snippet(lcd.LCD(12, 11, 5, 4, 3, 2).begin(16, 2))
setup.add_snippet(lcd.LCD(12, 11, 5, 4, 3, 2).print('"Hello World!"'))

# Loop: Display counter
loop.add_snippet(lcd.LCD(12, 11, 5, 4, 3, 2).setCursor(0, 1))
loop.add_snippet(lcd.LCD(12, 11, 5, 4, 3, 2).print('millis() / 1000'))
loop.add_snippet(time.delay(100))

out = combine.Combine()
out.add_main()
result = out.run()
