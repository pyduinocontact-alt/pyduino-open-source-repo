int potValue = 0;
int brightness = 0;
long distance = 0;
int pos = 0;
int i = 0;
int ledState = 0;
String message = "Hello";

#include <Adafruit_BMP085.h>
#include <Adafruit_GFX.h>
#include <Adafruit_NeoPixel.h>
#include <Adafruit_SSD1306.h>
#include <Adafruit_ST7735.h>
#include <DHT.h>
#include <DallasTemperature.h>
#include <EEPROM.h>
#include <Ethernet.h>
#include <IRremote.h>
#include <Keyboard.h>
#include <LiquidCrystal.h>
#include <LiquidCrystal_I2C.h>
#include <MPU6050.h>
#include <Mouse.h>
#include <OneWire.h>
#include <PubSubClient.h>
#include <RF24.h>
#include <RTClib.h>
#include <SD.h>
#include <SPI.h>
#include <Servo.h>
#include <SoftwareSerial.h>
#include <Stepper.h>
#include <TimerOne.h>
#include <WiFi.h>
#include <Wire.h>
#include <avr/power.h>
#include <avr/sleep.h>
#include <avr/wdt.h>
#include <nRF24L01.h>

void setup() {
	pinMode(13, OUTPUT);pinMode(2, INPUT_PULLUP);Serial.begin(9600);
	SoftwareSerial mySerial(10,11);
	mySerial.begin(9600);
	DHT dht(4,DHT11);
	dht.begin();
	pinMode(7,OUTPUT);
	pinMode(8,INPUT);
	Adafruit_BMP085 bmp;
	bmp.begin();
	MPU6050 mpu;
	mpu.initialize();
	OneWire oneWire_dsTemp(5);
	DallasTemperature sensors_dsTemp(&oneWire_dsTemp);
	sensors_dsTemp.begin();
	LiquidCrystal lcd(12,11,5,4,3,2);
	lcd.begin(16,2);
	LiquidCrystal_I2C lcdI2C(0x27,16,2);
	lcdI2C.init();
	lcdI2C.backlight();
	Adafruit_SSD1306 display(128,64,&Wire,-1);
	display.begin(SSD1306_SWITCHCAPVCC,0x3c);
	display.clearDisplay();
	display.display();
	Adafruit_ST7735 tft = Adafruit_ST7735(10,8,9);
	tft.initR(INITR_BLACKTAB);
	tft.setRotation(1);
	Servo myServo;
	myServo.attach(9);
	Stepper myStepper(200,8,9,10,11);
	Stepper myStepper(200,8,9,10,11);
	myStepper.setSpeed(60);
	Adafruit_NeoPixel strip = Adafruit_NeoPixel(10,6,NEO_GRB + NEO_KHZ800);
	strip.begin();
	strip.show();
	Wire.begin();
	SPI.begin();
	RF24 radio(9,10);
	radio.begin();
	RF24 radio(9,10);
	radio.begin();
	radio.openWritingPipe(0xF0F0F0F0E1LL);
	RF24 radio(9,10);
	radio.begin();
	radio.openWritingPipe(0xF0F0F0F0E1LL);
	radio.setPALevel(RF24_PA_LOW);
	SD.begin(4);
	WiFi.begin("YourSSID","YourPassword");
	while (WiFi.status() != WL_CONNECTED) { delay(500); }
	IPAddress myIP = WiFi.localIP();
	byte mac[] = { "0xDE, 0xAD, 0xBE, 0xEF, 0xFE, 0xED" };
	Ethernet.begin(mac);
	WiFiClient mqttClientWiFiClient;
	PubSubClient mqttClient(mqttClientWiFiClient);
	mqttClient.setServer("broker.hivemq.com",1883);
	randomSeed(analogRead(0));
	attachInterrupt(digitalPinToInterrupt(2), buttonISR, FALLING);
	Timer1.initialize(1000000);
	Timer1.initialize(1000000);
	Timer1.attachInterrupt(timerCallback);
	wdt_enable(WDTO_2S);
	set_sleep_mode(SLEEP_MODE_PWR_SAVE);
	// String message operations
	Keyboard.begin();
	Mouse.begin();
	IRrecv irrecv(11);
	decode_results results;
	irrecv.enableIRIn();
	RTC_DS3231 rtc;
	rttemp();
	if(!rtc.begin()) { /* handle error */ }
	SoftwareSerial sim(10,11);
	sim.begin(9600);
	
}

void loop() {
	digitalWrite(13, HIGH);delay(500);
	digitalWrite(13, LOW);delay(500);
	int buttonState = 0;
	int reading = digitalRead(2);
	static int __lastState = HIGH;
	static unsigned long lastDebounceTime = 0;
	if (reading != __lastState) { lastDebounceTime = millis(); }
	if ((millis() - lastDebounceTime) > 50) { buttonState = reading; }
	__lastState = reading;
	potValue = analogRead(A0);for(int brightness = 0; brightness <= 255; brightness++) {
	  analogWrite(9, brightness);
	  delay(5);
	}Serial.begin(9600);
	Serial.println("Arduino All-in-One Demo");
	SoftwareSerial mySerial(10,11);
	mySerial.begin(9600);
	mySerial.println("SoftSerial Ready");
	DHT dht(4,DHT11);
	dht.begin();
	float temp = dht.readTemperature();
	DHT dht(4,DHT11);
	dht.begin();
	float temp = dht.readTemperature();
	float humidity = dht.readHumidity();
	pinMode(7,OUTPUT);
	pinMode(8,INPUT);
	digitalWrite(7,LOW);
	delayMicroseconds(2);
	digitalWrite(7,HIGH);
	delayMicroseconds(10);
	digitalWrite(7,LOW);
	long duration = pulseIn(8,HIGH);
	distance = duration/58;
	Adafruit_BMP085 bmp;
	bmp.begin();
	float bmpTemp = bmp.readTemperature();
	Adafruit_BMP085 bmp;
	bmp.begin();
	float bmpTemp = bmp.readTemperature();
	int32_t pressure = bmp.readPressure();
	MPU6050 mpu;
	mpu.initialize();
	int16_t ax,ay,az;
	mpu.getAcceleration(&ax,&ay,&az);
	MPU6050 mpu;
	mpu.initialize();
	int16_t ax,ay,az;
	mpu.getAcceleration(&ax,&ay,&az);
	int16_t gx,gy,gz;
	mpu.getRotation(&gx,&gy,&gz);
	OneWire oneWire_dsTemp(5);
	DallasTemperature sensors_dsTemp(&oneWire_dsTemp);
	sensors_dsTemp.begin();
	sensors_dsTemp.requestTemperatures();
	float dsTemperature = sensors_dsTemp.getTempCByIndex(0);
	LiquidCrystal lcd(12,11,5,4,3,2);
	lcd.begin(16,2);
	lcd.clear();
	LiquidCrystal lcd(12,11,5,4,3,2);
	lcd.begin(16,2);
	lcd.clear();
	lcd.setCursor(0,0);
	LiquidCrystal lcd(12,11,5,4,3,2);
	lcd.begin(16,2);
	lcd.clear();
	lcd.setCursor(0,0);
	lcd.print("Temperature:");
	LiquidCrystal lcd(12,11,5,4,3,2);
	lcd.begin(16,2);
	lcd.clear();
	lcd.setCursor(0,0);
	lcd.print("Temperature:");
	lcd.setCursor(0,1);
	LiquidCrystal lcd(12,11,5,4,3,2);
	lcd.begin(16,2);
	lcd.clear();
	lcd.setCursor(0,0);
	lcd.print("Temperature:");
	lcd.setCursor(0,1);
	lcd.print(temp);
	LiquidCrystal_I2C lcdI2C(0x27,16,2);
	lcdI2C.init();
	lcdI2C.backlight();
	lcdI2C.print("I2C LCD Ready");
	Adafruit_SSD1306 display(128,64,&Wire,-1);
	display.begin(SSD1306_SWITCHCAPVCC,0x3c);
	display.clearDisplay();
	display.display();
	display.clearDisplay();
	Adafruit_SSD1306 display(128,64,&Wire,-1);
	display.begin(SSD1306_SWITCHCAPVCC,0x3c);
	display.clearDisplay();
	display.display();
	display.clearDisplay();
	display.setTextSize(2);
	Adafruit_SSD1306 display(128,64,&Wire,-1);
	display.begin(SSD1306_SWITCHCAPVCC,0x3c);
	display.clearDisplay();
	display.display();
	display.clearDisplay();
	display.setTextSize(2);
	display.setTextColor(SSD1306_WHITE);
	Adafruit_SSD1306 display(128,64,&Wire,-1);
	display.begin(SSD1306_SWITCHCAPVCC,0x3c);
	display.clearDisplay();
	display.display();
	display.clearDisplay();
	display.setTextSize(2);
	display.setTextColor(SSD1306_WHITE);
	display.setCursor(0,0);
	Adafruit_SSD1306 display(128,64,&Wire,-1);
	display.begin(SSD1306_SWITCHCAPVCC,0x3c);
	display.clearDisplay();
	display.display();
	display.clearDisplay();
	display.setTextSize(2);
	display.setTextColor(SSD1306_WHITE);
	display.setCursor(0,0);
	display.println("OLED");
	Adafruit_SSD1306 display(128,64,&Wire,-1);
	display.begin(SSD1306_SWITCHCAPVCC,0x3c);
	display.clearDisplay();
	display.display();
	display.clearDisplay();
	display.setTextSize(2);
	display.setTextColor(SSD1306_WHITE);
	display.setCursor(0,0);
	display.println("OLED");
	display.display();
	Adafruit_ST7735 tft = Adafruit_ST7735(10,8,9);
	tft.initR(INITR_BLACKTAB);
	tft.setRotation(1);
	tft.fillScreen(ST77XX_BLACK);
	Adafruit_ST7735 tft = Adafruit_ST7735(10,8,9);
	tft.initR(INITR_BLACKTAB);
	tft.setRotation(1);
	tft.fillScreen(ST77XX_BLACK);
	tft.setCursor(10,10);
	Adafruit_ST7735 tft = Adafruit_ST7735(10,8,9);
	tft.initR(INITR_BLACKTAB);
	tft.setRotation(1);
	tft.fillScreen(ST77XX_BLACK);
	tft.setCursor(10,10);
	tft.print("TFT Display");
	for(int pos = 0; pos <= 180; pos++) {
	  Servo myServo;
	  myServo.attach(9);
	  myServo.write(pos);
	  delay(15);
	}Stepper myStepper(200,8,9,10,11);
	myStepper.setSpeed(60);
	myStepper.step(100);
	for(int i = 0; i < 10; i++) {
	  Adafruit_NeoPixel strip = Adafruit_NeoPixel(10,6,NEO_GRB + NEO_KHZ800);
	  strip.begin();
	  strip.show();
	  strip.setPixelColor(i,strip.Color(255,0,0));
	}Adafruit_NeoPixel strip = Adafruit_NeoPixel(10,6,NEO_GRB + NEO_KHZ800);
	strip.begin();
	strip.show();
	strip.setPixelColor(i,strip.Color(255,0,0));
	strip.show();
	tone(8,1000,100);
	delay(200);
	EEPROM.write(0,42);
	int eepromValue = EEPROM.read(0);
	SD.begin(4);
	File f = SD.open("data.txt", FILE_WRITE);
	SD.begin(4);
	File f = SD.open("data.txt", FILE_WRITE);
	f.print("Temperature: ");
	SD.begin(4);
	File f = SD.open("data.txt", FILE_WRITE);
	f.print("Temperature: ");
	f.close();
	if(temp > 25) {
	  digitalWrite(13, HIGH);
	} else {
	  digitalWrite(13, LOW);
	}switch(command) {
	  case 1:
	    Serial.println("Option 1");
	    break;
	  case 2:
	    Serial.println("Option 2");
	    break;
	  case 3:
	    Serial.println("Option 3");
	    break;
	  default:
	    Serial.println("Unknown");
	}ledState = (distance < 10) ? HIGH : LOW;while(digitalRead(2) == LOW) {
	  delay(10);
	}long mappedValue = map(potValue,0,1023,0,255);
	long constrainedValue = constrain(mappedValue,0,255);
	long randomNum = random(0,100);
	unsigned long pulseWidth = pulseIn(7,HIGH,10000);
	bitSet(myByte,3);
	bitClear(myByte,2);
	wdt_enable(WDTO_2S);
	wdt_reset();
	// Free memory function
	extern int __heap_start, *__brkval;
	int freeMemory() {
	  int v;
	  return (int) &v - (__brkval == 0 ? (int) &__heap_start : (int) __brkval);
	}
	int freeMem = freeMemory();
	// String message operations
	message.concat(" World");
	// String message operations
	message.concat(" World");
	int msgLen = message.length();
	IRrecv irrecv(11);
	decode_results results;
	irrecv.enableIRIn();
	if(irrecv.decode(&results)) {
	  // Process results.value
	  irrecv.resume();
	}
	
}