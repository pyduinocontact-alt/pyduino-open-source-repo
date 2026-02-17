!python
from libs.arduino import basics, lcd, combine, time, headers

# LCD Autoscroll
# Demonstrates automatic scrolling text

headers.add('<LiquidCrystal.h>')

setup = basics.setup()
loop = basics.loop()

# Setup
setup.add_snippet(lcd.LCD(12, 11, 5, 4, 3, 2).begin(16, 2))

# Loop: Scrolling text
loop.add_snippet(lcd.LCD(12, 11, 5, 4, 3, 2).setCursor(0, 0))
loop.add_snippet(lcd.LCD(12, 11, 5, 4, 3, 2).print('millis() / 1000'))
loop.add_snippet('lcd.autoscroll();')

loop.add_snippet('for (int i = 0; i < 10; i++) {')
loop.add_snippet(lcd.LCD(12, 11, 5, 4, 3, 2).print('" "'))
loop.add_snippet(time.delay(500))
loop.add_snippet('}')

loop.add_snippet('lcd.noAutoscroll();')
loop.add_snippet(lcd.LCD(12, 11, 5, 4, 3, 2).clear())
loop.add_snippet(time.delay(1000))

out = combine.Combine()
out.add_main()
result = out.run()
