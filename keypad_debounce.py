"""
Keypad debouncing example using PyDuino framework
Converts Arduino debouncing logic to Python
"""

from libs.arduino import basics, keypad, serial, time, combine

# Create setup and loop collectors
setup = basics.setup()
loop = basics.loop()

# Create a 4x4 keypad (modify pins as needed)
kpd = keypad.Keypad4x4('keypad', row_pins=[9, 8, 7, 6], col_pins=[5, 4, 3, 2])

# Add keypad setup
setup.add_snippet(kpd.setup().ret())

# Initialize serial communication
serial.begin(9600, setup)

# Debounce variables (global scope)
debounce_vars = """
unsigned long lastDebounceTime = 0;
const unsigned long debounceDelay = 30;
char lastKey = NO_KEY;
"""

# Debouncing logic in loop
debounce_logic = """
  char key = keypad.getKey();
  
  if (key != lastKey) {
    lastDebounceTime = millis();
  }
  
  if ((millis() - lastDebounceTime) > debounceDelay) {
    if (key != NO_KEY) {
      // VALID keypress
      Serial.println(key);
    }
  }
  
  lastKey = key;
"""

loop.add_snippet(debounce_logic)

# Generate the complete sketch
sketch = combine.code_gen(
    setup.ret(),
    loop.ret(),
    globals_code=debounce_vars
)

# Print or save the generated Arduino code
print(sketch)

# Optionally save to a file
with open('keypad_debounce.ino', 'w') as f:
    f.write(sketch)
    print("\n✓ Arduino sketch saved to keypad_debounce.ino")
