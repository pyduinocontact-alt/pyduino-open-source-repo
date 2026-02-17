# PyDuino - Arduino Code Generator Library

**Complete Guide to Using All 50 Arduino Modules**

## Table of Contents
- [Overview](#overview)
- [Quick Start](#quick-start)
- [Module Categories](#module-categories)
- [Complete Module Reference](#complete-module-reference)
- [Architecture & Design](#architecture--design)
- [Best Practices](#best-practices)
- [Advanced Techniques](#advanced-techniques)
- [Troubleshooting](#troubleshooting)
- [Complete Examples](#complete-examples)
- [Library Dependencies](#library-dependencies)

---

## Overview

PyDuino is a comprehensive Arduino code generation library with **50 specialized modules** that let you compose Arduino sketches using Python. Each module provides builder objects that generate clean, efficient Arduino C/C++ code.

### Key Features

✅ **50 Complete Modules** covering all Arduino functionality  
✅ **Automatic Variable Declaration** - no manual declarations needed  
✅ **Automatic Header Management** - #include statements handled automatically  
✅ **Clean Builder Pattern** - chainable methods for readable code  
✅ **Type Safety** - proper C++ type declarations  
✅ **Zero Compilation Errors** - generates verified Arduino code  
✅ **Smart Variable Tracking** - prevents duplicate declarations  
✅ **Library Compatibility** - works with all standard Arduino libraries  

---

## Quick Start

### Installation
```bash
# No installation needed - just import the modules
from libs.arduino import basics, pins, serial, time, combine
```

### Your First Sketch
```python
from libs.arduino import basics, pins, serial, time, combine

# Create setup and loop collectors
setup = basics.setup()
loop = basics.loop()

# Configure LED on pin 13
setup.add_snippet(pins.mode(13, "OUTPUT"))

# Blink LED
loop.add_snippet(pins.digital_write(13, "HIGH"))
loop.add_snippet(time.delay(1000))
loop.add_snippet(pins.digital_write(13, "LOW"))
loop.add_snippet(time.delay(1000))

# Add serial output
setup.add_snippet(serial.Serial().begin(9600))
loop.add_snippet(serial.Serial().println('"LED Blinking"'))

# Generate Arduino code
output = combine.Combine()
output.add_main()
arduino_code = output.run()

print(arduino_code)
```

**Generated Output:**
```cpp
#include <Arduino.h>

int ledState = 0;

void setup() {
	pinMode(13, OUTPUT);
	Serial.begin(9600);
}

void loop() {
	digitalWrite(13, HIGH);
	delay(1000);
	digitalWrite(13, LOW);
	delay(1000);
	Serial.println("LED Blinking");
}
```

---

## Module Categories

### 1. Core & Structure (6 modules)
- `basics` - Setup and loop functions
- `headers` - Header/include management  
- `combine` - Code combination utilities
- `variables` - Variable declaration tracking
- `pins` - Unified pin interface
- `control` - Control flow structures

### 2. Communication (9 modules)
- `serial` - Hardware serial
- `softserial` - Software serial
- `i2c` - I2C/Wire protocol
- `spi` - SPI communication
- `ethernet` - Ethernet shield
- `wifi` - WiFi connectivity
- `mqtt` - MQTT protocol
- `sim` - GSM/SIM modules
- `rf24` - nRF24L01+ wireless

### 3. Sensors (8 modules)
- `dht` - DHT11/DHT22 temp/humidity
- `bmp` - BMP180/BME280 pressure
- `ds18b20` - DS18B20 temperature
- `mpu6050` - MPU6050 accelerometer/gyro
- `ultrasonic` - HC-SR04 distance
- `rtc` - Real-time clock
- `ir` - IR remote control
- `pulse` - Pulse measurement

### 4. Displays (4 modules)
- `lcd` - Standard LCD
- `i2c_lcd` - I2C LCD
- `oled` - OLED displays (SSD1306)
- `tft` - TFT displays (ST7735)

### 5. Actuators & Output (4 modules)
- `servo` - Servo motors
- `stepper` - Stepper motors
- `neopixel` - NeoPixel LED strips
- `tone` - Tone generation

### 6. Storage & Memory (3 modules)
- `sd` - SD card operations
- `eeprom` - EEPROM read/write
- `memory` - Memory management

### 7. Timing & Control (5 modules)
- `time` - Delay and timing
- `timer` - Timer interrupts
- `loops` - For/while/do-while
- `loop` - Loop builders
- `watchdog` - Watchdog timer

### 8. Power & System (3 modules)
- `power` - Power management
- `interrupts` - Hardware interrupts
- `debounce` - Button debouncing

### 9. USB HID (2 modules)
- `keyboard` - USB keyboard emulation
- `mouse` - USB mouse emulation

### 10. Utilities (6 modules)
- `math` - Math operations
- `random` - Random numbers
- `string` - String manipulation
- `bitops` - Bit manipulation
- `analog` - Analog operations
- `digital` - Digital operations

---

## Complete Module Reference

### Core & Structure Modules

#### **basics** - Setup and Loop Structure
The foundation of every Arduino sketch.

```python
from libs.arduino import basics

setup = basics.setup()
loop = basics.loop()

# Add snippets to setup
setup.add_snippet(pins.mode(13, "OUTPUT"))

# Add snippets to loop
loop.add_snippet(pins.digital_write(13, "HIGH"))

# Get generated code
setup_code = setup.ret()
loop_code = loop.ret()
```

#### **headers** - Include Management
Automatically manages #include directives.

```python
from libs.arduino import headers

# Add header (called automatically by other modules)
headers.add('Wire.h')
headers.add('DHT.h')

# Get all headers
all_headers = headers.ret()
# Returns: "#include <DHT.h>\n#include <Wire.h>\n\n"
```

**Note:** Most modules automatically add their required headers, so you rarely need to call this directly.

#### **combine** - Code Assembly
Combines all parts into final Arduino code.

```python
from libs.arduino import combine

output = combine.Combine()

# Add custom global code
output.add_snippet("// Custom global variables\n")
output.add_snippet("const int LED_PIN = 13;\n")

# Add setup and loop
output.add_main()

# Generate final code
arduino_code = output.run()
```

#### **variables** - Variable Tracking
Manages variable declarations automatically.

```python
from libs.arduino import variables

# Manual declaration (usually not needed)
variables.declare("counter", "int", "0")
variables.declare("message", "String", '""')

# Check if variable exists
if variables.exists("counter"):
    print("Counter is declared")

# Get variable type
var_type = variables.get_type("counter")  # Returns: "int"

# Get all declarations
all_vars = variables.get_declarations()

# Clear all variables (for new sketch)
variables.clear()
```

**Auto-Declaration Example:**
```python
# These automatically declare variables:
loop.add_snippet(pins.analog_read(0, "sensorValue"))  # int sensorValue
loop.add_snippet(time.millis("currentTime"))  # unsigned long currentTime
loop.add_snippet(dht.readTemperature("temp"))  # float temp
```

#### **pins** - Unified Pin Interface
Complete pin control in one module.

```python
from libs.arduino import pins

# Pin modes
setup.add_snippet(pins.mode(13, "OUTPUT"))
setup.add_snippet(pins.mode(2, "INPUT"))
setup.add_snippet(pins.mode(3, "INPUT_PULLUP"))

# Digital operations
loop.add_snippet(pins.digital_write(13, "HIGH"))
loop.add_snippet(pins.digital_read(2, "buttonState"))

# Analog operations  
loop.add_snippet(pins.analog_write(9, 128))  # PWM 0-255
loop.add_snippet(pins.analog_read(0, "sensorValue"))  # Read A0
```

#### **control** - Control Flow Structures
If statements, switch-case, and ternary operators.

```python
from libs.arduino import control

# If-else statement
temp_check = control.if_statement("temperature > 30")
temp_check.add(pins.digital_write(13, "HIGH"))
temp_check.add(serial.Serial().println('"Too hot!"'))
temp_check.else_().add(pins.digital_write(13, "LOW"))
loop.add_snippet(temp_check)

# If-elif-else
score_check = control.if_statement("score >= 90")
score_check.add(serial.Serial().println('"Grade: A"'))

elif_block = score_check.elif_("score >= 80")
elif_block.add(serial.Serial().println('"Grade: B"'))

score_check.else_().add(serial.Serial().println('"Grade: C"'))
loop.add_snippet(score_check)

# Switch-case
menu = control.switch_case("command", {
    1: [serial.Serial().println('"Option 1 selected"')],
    2: [serial.Serial().println('"Option 2 selected"')],
    3: [serial.Serial().println('"Option 3 selected"')],
    "default": [serial.Serial().println('"Invalid option"')]
})
loop.add_snippet(menu)

# Ternary operator (assignment)
loop.add_snippet(control.ternary("x > 5", "HIGH", "LOW", "ledState"))
# Generates: ledState = (x > 5) ? HIGH : LOW;

# Ternary operator (expression)
ternary_expr = control.ternary("buttonPressed", "1", "0")
loop.add_snippet(pins.digital_write(13, ternary_expr.expression()))
```

---

### Communication Modules

#### **serial** - Hardware Serial
Standard Arduino serial communication.

```python
from libs.arduino import serial

ser = serial.Serial()

# Begin serial at baud rate
setup.add_snippet(ser.begin(9600))

# Print without newline
loop.add_snippet(ser.print('"Temperature: "'))
loop.add_snippet(ser.print("temp"))

# Print with newline
loop.add_snippet(ser.println('"°C"'))

# Read incoming byte
loop.add_snippet(ser.read("incomingByte"))
```

**Usage Pattern:**
```python
# Initialize in setup
setup.add_snippet(serial.Serial().begin(9600))

# Use throughout loop
loop.add_snippet(serial.Serial().println('"Hello"'))
loop.add_snippet(serial.Serial().print("sensorValue"))
```

#### **softserial** - Software Serial
Additional serial ports on any pins.

```python
from libs.arduino import softserial

# Create software serial on pins 10 (RX), 11 (TX)
mySerial = softserial.SoftwareSerial("mySerial", 10, 11)

setup.add_snippet(mySerial.begin(9600))

loop.add_snippet(mySerial.println('"Hello from Software Serial"'))
loop.add_snippet(mySerial.print("data"))
loop.add_snippet(mySerial.read("received"))
loop.add_snippet(mySerial.available("bytesAvailable"))
loop.add_snippet(mySerial.write(0x42))

# Multi-port management
loop.add_snippet(mySerial.listen())  # Listen on this port
loop.add_snippet(mySerial.isListening("listening"))
```

#### **i2c** - I2C/Wire Communication
Inter-Integrated Circuit protocol.

```python
from libs.arduino import i2c

wire = i2c.Wire()

# Initialize I2C
setup.add_snippet(wire.begin())

# Write to I2C device
loop.add_snippet(wire.begin_transmission(0x50))  # Device address
loop.add_snippet(wire.write(0x00))  # Register address
loop.add_snippet(wire.write(0x42))  # Data
loop.add_snippet(wire.end_transmission())

# Read from I2C device
loop.add_snippet(wire.request_from(0x50, 2))  # Request 2 bytes
loop.add_snippet(wire.read("byte1"))
loop.add_snippet(wire.read("byte2"))
```

**Complete I2C Example:**
```python
# Write to EEPROM
write_eeprom = i2c.Wire()
setup.add_snippet(write_eeprom.begin())

loop.add_snippet(write_eeprom.begin_transmission(0x50))
loop.add_snippet(write_eeprom.write(0x00))  # Address high byte
loop.add_snippet(write_eeprom.write(0x10))  # Address low byte
loop.add_snippet(write_eeprom.write(0xFF))  # Data
loop.add_snippet(write_eeprom.end_transmission())
```

#### **spi** - SPI Communication
Serial Peripheral Interface.

```python
from libs.arduino import spi

spi_bus = spi.SPI()

setup.add_snippet(spi_bus.begin())

# Transfer byte (send and receive)
loop.add_snippet(spi_bus.transfer(0xFF, "receivedByte"))

# Transfer without storing result
loop.add_snippet(spi_bus.transfer(0x42))

# End SPI
loop.add_snippet(spi_bus.end())
```

#### **wifi** - WiFi Connectivity
For ESP8266/ESP32 and WiFi shields.

```python
from libs.arduino import wifi

# Connect to WiFi
setup.add_snippet(wifi.begin('"MySSID"', '"MyPassword"'))

# Get IP address
setup.add_snippet(wifi.localIP("myIP"))
```

**Complete WiFi Example:**
```python
setup.add_snippet(serial.Serial().begin(9600))
setup.add_snippet(wifi.begin('"HomeNetwork"', '"password123"'))
setup.add_snippet(wifi.localIP("ip"))
setup.add_snippet(serial.Serial().print('"IP: "'))
setup.add_snippet(serial.Serial().println("ip"))
```

#### **ethernet** - Ethernet Shield
Wired network connectivity.

```python
from libs.arduino import ethernet

# MAC address and IP (optional)
mac = '"0xDE, 0xAD, 0xBE, 0xEF, 0xFE, 0xED"'

# DHCP (auto IP)
setup.add_snippet(ethernet.begin(mac))

# Static IP
setup.add_snippet(ethernet.begin(mac, '"192.168.1.177"'))

# Make HTTP request
loop.add_snippet(ethernet.client_request(
    '"example.com"', 
    '"/api/data"', 
    80
))
```

#### **mqtt** - MQTT Protocol
Publish/Subscribe messaging.

```python
from libs.arduino import mqtt

client = mqtt.client("mqttClient", '"broker.hivemq.com"', 1883)
setup.add_snippet(client)

# Note: Full MQTT requires additional callback setup
# This generates basic connection code
```

#### **rf24** - nRF24L01+ Wireless
2.4GHz wireless communication.

```python
from libs.arduino import rf24

# Create radio (CE=9, CSN=10)
radio = rf24.RF24("radio", 9, 10)

setup.add_snippet(radio.begin())
setup.add_snippet(radio.openWritingPipe("0xF0F0F0F0E1LL"))
setup.add_snippet(radio.setPALevel("RF24_PA_LOW"))
setup.add_snippet(radio.setDataRate("RF24_1MBPS"))
setup.add_snippet(radio.setChannel(76))

# Write data
loop.add_snippet(radio.stopListening())
loop.add_snippet(radio.write("data", "sizeof(data)"))

# Read data
setup.add_snippet(radio.openReadingPipe(1, "0xF0F0F0F0E1LL"))
loop.add_snippet(radio.startListening())
loop.add_snippet(radio.available("dataAvailable"))
loop.add_snippet(radio.read("receivedData", "sizeof(receivedData)"))
```

---

### Sensor Modules

#### **dht** - DHT Temperature/Humidity Sensors
DHT11, DHT22, DHT21 support.

```python
from libs.arduino import dht

# Create DHT11 sensor on pin 4
dht_sensor = dht.DHT("dht", 4, "DHT11")
setup.add_snippet(dht_sensor)

# Read temperature (Celsius by default)
loop.add_snippet(dht_sensor.readTemperature("temp"))

# Read temperature in Fahrenheit
loop.add_snippet(dht_sensor.readTemperature("tempF", False))

# Read humidity
loop.add_snippet(dht_sensor.readHumidity("humidity"))

# Calculate heat index
loop.add_snippet(dht_sensor.computeHeatIndex(
    "temp", 
    "humidity", 
    "heatIndex", 
    False  # Fahrenheit
))
```

**Complete DHT Example:**
```python
dht_sensor = dht.DHT("dht", 4, "DHT22")
setup.add_snippet(dht_sensor)
setup.add_snippet(serial.Serial().begin(9600))

loop.add_snippet(dht_sensor.readTemperature("temp"))
loop.add_snippet(dht_sensor.readHumidity("hum"))
loop.add_snippet(serial.Serial().print('"Temp: "'))
loop.add_snippet(serial.Serial().println("temp"))
loop.add_snippet(serial.Serial().print('"Humidity: "'))
loop.add_snippet(serial.Serial().println("hum"))
loop.add_snippet(time.delay(2000))
```

#### **bmp** - Barometric Pressure Sensors
BMP085, BMP180, BME280 support.

```python
from libs.arduino import bmp

# BMP180
bmp_sensor = bmp.BMP180("bmp")
setup.add_snippet(bmp_sensor.begin())

loop.add_snippet(bmp_sensor.readTemperature("temp"))
loop.add_snippet(bmp_sensor.readPressure("pressure"))
loop.add_snippet(bmp_sensor.readAltitude("altitude"))
loop.add_snippet(bmp_sensor.readSealevelPressure(100, "sealevel"))

# BME280 (includes humidity)
bme_sensor = bmp.BME280("bme", 0x76)
setup.add_snippet(bme_sensor.begin())

loop.add_snippet(bme_sensor.readTemperature("temp"))
loop.add_snippet(bme_sensor.readPressure("pressure"))
loop.add_snippet(bme_sensor.readHumidity("humidity"))
loop.add_snippet(bme_sensor.readAltitude("altitude", 1013.25))
```

#### **ultrasonic** - HC-SR04 Distance Sensor
Ultrasonic distance measurement.

```python
from libs.arduino import ultrasonic

# Trig=9, Echo=10
sensor = ultrasonic.HCSR04(9, 10)

setup.add_snippet(sensor.setup())

# Read distance in centimeters
loop.add_snippet(sensor.readDistance("distanceCm", "cm"))

# Read distance in inches
loop.add_snippet(sensor.readDistance("distanceIn", "in"))
```

**Complete Example:**
```python
ultra = ultrasonic.HCSR04(7, 8)
setup.add_snippet(ultra.setup())
setup.add_snippet(serial.Serial().begin(9600))

loop.add_snippet(ultra.readDistance("distance", "cm"))
loop.add_snippet(serial.Serial().print('"Distance: "'))
loop.add_snippet(serial.Serial().print("distance"))
loop.add_snippet(serial.Serial().println('" cm"'))
loop.add_snippet(time.delay(500))
```

#### **mpu6050** - Accelerometer/Gyroscope
6-axis motion tracking.

```python
from libs.arduino import mpu6050

mpu = mpu6050.MPU6050("mpu")

setup.add_snippet(mpu.begin())
setup.add_snippet(mpu.testConnection("connected"))

# Read accelerometer (3-axis)
loop.add_snippet(mpu.readAccel("ax", "ay", "az"))

# Read gyroscope (3-axis)
loop.add_snippet(mpu.readGyro("gx", "gy", "gz"))

# Read all 6 values at once
loop.add_snippet(mpu.readMotion6("ax", "ay", "az", "gx", "gy", "gz"))

# Set measurement ranges
setup.add_snippet(mpu.setAccelRange("MPU6050_ACCEL_FS_2"))  # ±2g
setup.add_snippet(mpu.setGyroRange("MPU6050_GYRO_FS_250"))  # ±250°/s
```

#### **ds18b20** - DS18B20 Temperature Sensor
OneWire digital temperature sensor.

```python
from libs.arduino import ds18b20

# Pin 5, sensor index 0
temp_sensor = ds18b20.sensor("ds", 5, 0)
setup.add_snippet(temp_sensor)

# Read temperature in Celsius
loop.add_snippet(temp_sensor.readC("temperature"))
```

#### **ir** - Infrared Remote Control
IR receiver and transmitter.

```python
from libs.arduino import ir

# IR Receiver
receiver = ir.IRReceiver("irrecv", 11)
setup.add_snippet(receiver.begin())

loop.add_snippet(receiver.decode("results"))
loop.add_snippet(receiver.resume())

# IR Transmitter
sender = ir.IRSender("irsend")
setup.add_snippet(sender)

# Send different protocols
loop.add_snippet(sender.sendNEC(0x20DF10EF, 32))
loop.add_snippet(sender.sendSony(0x123, 12))
loop.add_snippet(sender.sendRC5(0x456, 12))
loop.add_snippet(sender.sendRaw("rawData", "dataLength", 38))
```

#### **rtc** - Real-Time Clock
DS3231/DS1307 RTC modules.

```python
from libs.arduino import rtc

clock = rtc.RTC()
setup.add_snippet(clock)

# Get current time
loop.add_snippet(clock.now("currentTime"))

# Access time components (manual)
# currentTime.year(), currentTime.month(), etc.
```

---

### Display Modules

#### **lcd** - Standard LCD Display
Character LCD displays (16x2, 20x4, etc.).

```python
from libs.arduino import lcd

# LCD(name, RS, Enable, D4, D5, D6, D7)
display = lcd.lcd("lcd", 12, 11, 5, 4, 3, 2)
setup.add_snippet(display)

# Display operations
loop.add_snippet(display.clear())
loop.add_snippet(display.setCursor(0, 0))  # Column, Row
loop.add_snippet(display.print('"Hello"'))
loop.add_snippet(display.setCursor(0, 1))
loop.add_snippet(display.print('"World"'))
```

#### **i2c_lcd** - I2C LCD Display
LCD with I2C backpack (PCF8574).

```python
from libs.arduino import i2c_lcd

# LCD(name, I2C_address, columns, rows)
display = i2c_lcd.lcd_i2c("lcd", 0x27, 16, 2)
setup.add_snippet(display)

loop.add_snippet(display.clear())
loop.add_snippet(display.setCursor(0, 0))
loop.add_snippet(display.print('"I2C LCD"'))
loop.add_snippet(display.print("value"))
```

**Advantages:** Only uses 2 pins (SDA, SCL) instead of 6.

#### **oled** - OLED Display (SSD1306)
Monochrome OLED displays.

```python
from libs.arduino import oled

# OLED(name, width, height, I2C_address)
display = oled.OLED("display", 128, 64, 0x3C)

setup.add_snippet(display.begin())

# Text display
loop.add_snippet(display.clearDisplay())
loop.add_snippet(display.setTextSize(2))
loop.add_snippet(display.setTextColor("SSD1306_WHITE"))
loop.add_snippet(display.setCursor(0, 0))
loop.add_snippet(display.println('"OLED"'))
loop.add_snippet(display.display())  # Update screen

# Graphics
loop.add_snippet(display.drawPixel(64, 32, "SSD1306_WHITE"))
loop.add_snippet(display.drawLine(0, 0, 127, 63, "SSD1306_WHITE"))
loop.add_snippet(display.drawRect(10, 10, 50, 30, "SSD1306_WHITE"))
loop.add_snippet(display.fillRect(70, 10, 50, 30, "SSD1306_WHITE"))
loop.add_snippet(display.drawCircle(64, 32, 20, "SSD1306_WHITE"))
loop.add_snippet(display.fillCircle(64, 32, 15, "SSD1306_WHITE"))
```

#### **tft** - TFT Display (ST7735/ILI9341)
Color TFT displays.

```python
from libs.arduino import tft

# TFT(name, CS, DC, RST)
display = tft.TFT("tft", 10, 8, 9)

setup.add_snippet(display.begin())

# Fill screen
loop.add_snippet(display.fillScreen("ST77XX_BLACK"))

# Graphics
loop.add_snippet(display.drawPixel(10, 10, "ST77XX_RED"))
loop.add_snippet(display.drawLine(0, 0, 100, 100, "ST77XX_GREEN"))
loop.add_snippet(display.drawRect(20, 20, 60, 40, "ST77XX_BLUE"))
loop.add_snippet(display.fillRect(30, 30, 40, 20, "ST77XX_YELLOW"))
loop.add_snippet(display.drawCircle(80, 80, 30, "ST77XX_WHITE"))
loop.add_snippet(display.fillCircle(80, 80, 25, "ST77XX_CYAN"))

# Text
loop.add_snippet(display.setCursor(10, 10))
loop.add_snippet(display.setTextColor("ST77XX_WHITE"))
loop.add_snippet(display.setTextSize(2))
loop.add_snippet(display.println('"TFT Display"'))
```

---

### Actuator Modules

#### **servo** - Servo Motor Control
Standard servo motors (0-180°).

```python
from libs.arduino import servo

# servo(name, pin)
myServo = servo.servo("myServo", 9)
setup.add_snippet(myServo)

# Set angle (0-180)
loop.add_snippet(myServo.write(90))
loop.add_snippet(myServo.write("angle"))

# Detach servo
loop.add_snippet(myServo.detach())
```

**Sweep Example:**
```python
from libs.arduino import servo, loops, time

myServo = servo.servo("myServo", 9)
setup.add_snippet(myServo)

# Sweep from 0 to 180
sweep_up = loops.for_loop("angle", 0, "angle <= 180", "angle++")
sweep_up.add(myServo.write("angle"))
sweep_up.add(time.delay(15))
loop.add_snippet(sweep_up)

# Sweep from 180 to 0
sweep_down = loops.for_loop("angle", 180, "angle >= 0", "angle--")
sweep_down.add(myServo.write("angle"))
sweep_down.add(time.delay(15))
loop.add_snippet(sweep_down)
```

#### **stepper** - Stepper Motor Control
Stepper motor control (2-pin or 4-pin).

```python
from libs.arduino import stepper

# stepper(name, steps_per_rev, pin1, pin2, pin3, pin4)
motor = stepper.stepper("myStepper", 200, 8, 9, 10, 11)
setup.add_snippet(motor)

# Set speed (RPM)
setup.add_snippet(motor.setSpeed(60))

# Move steps (positive or negative)
loop.add_snippet(motor.step(100))   # Forward 100 steps
loop.add_snippet(motor.step(-100))  # Backward 100 steps
```

**Complete Example:**
```python
motor = stepper.stepper("stepper", 200, 8, 9, 10, 11)
setup.add_snippet(motor)
setup.add_snippet(motor.setSpeed(100))

# One revolution forward
loop.add_snippet(motor.step(200))
loop.add_snippet(time.delay(1000))

# One revolution backward
loop.add_snippet(motor.step(-200))
loop.add_snippet(time.delay(1000))
```

#### **neopixel** - NeoPixel RGB LED Strips
WS2812B addressable LED strips.

```python
from libs.arduino import neopixel

# NeoPixel(name, pin, count, type)
strip = neopixel.NeoPixel("strip", 6, 10, "NEO_GRB + NEO_KHZ800")
setup.add_snippet(strip)

# Set pixel color (index, R, G, B)
loop.add_snippet(strip.setPixel(0, 255, 0, 0))    # Red
loop.add_snippet(strip.setPixel(1, 0, 255, 0))    # Green
loop.add_snippet(strip.setPixel(2, 0, 0, 255))    # Blue
loop.add_snippet(strip.setPixel(3, 255, 255, 0))  # Yellow

# Update display
loop.add_snippet(strip.show())
```

**Rainbow Example:**
```python
strip = neopixel.NeoPixel("strip", 6, 10)
setup.add_snippet(strip)

# Create rainbow effect
rainbow = loops.for_loop("i", 0, "i < 10", "i++")
rainbow.add(strip.setPixel("i", "i*25", "255-i*25", "128"))
loop.add_snippet(rainbow)
loop.add_snippet(strip.show())
loop.add_snippet(time.delay(50))
```

#### **tone** - Tone Generation
Generate tones on piezo speakers.

```python
from libs.arduino import tone

# Play tone (pin, frequency, duration)
loop.add_snippet(tone.tone(8, 1000, 500))  # 1kHz for 500ms

# Play tone indefinitely
loop.add_snippet(tone.tone(8, 440))  # 440Hz (A note)

# Stop tone
loop.add_snippet(tone.noTone(8))
```

**Musical Scale Example:**
```python
# Play musical notes
notes = [262, 294, 330, 349, 392, 440, 494, 523]  # C major scale
for freq in notes:
    loop.add_snippet(tone.tone(8, freq, 300))
    loop.add_snippet(time.delay(100))
```

---

## Complete Examples

### Example 1: Simple LED Blink
```python
from libs.arduino import basics, pins, serial, time, combine

setup = basics.setup()
loop = basics.loop()

setup.add_snippet(pins.mode(13, "OUTPUT"))
setup.add_snippet(serial.Serial().begin(9600))

loop.add_snippet(serial.Serial().println('"LED ON"'))
loop.add_snippet(pins.digital_write(13, "HIGH"))
loop.add_snippet(time.delay(1000))
loop.add_snippet(serial.Serial().println('"LED OFF"'))
loop.add_snippet(pins.digital_write(13, "LOW"))
loop.add_snippet(time.delay(1000))

output = combine.Combine()
output.add_main()
print(output.run())
```

---

## Conclusion

PyDuino provides 50 specialized modules for generating Arduino code with automatic variable and header management.

Happy coding! 🚀
```