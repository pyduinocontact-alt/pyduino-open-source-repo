"""BMP/BME sensor helpers for temperature and pressure sensing."""

from types import SimpleNamespace
from . import headers

# Library name mapping for Arduino Library Manager
LIBRARY_MAPPING = {
    'Adafruit_BMP085.h': 'Adafruit BMP085 Library',
    'Adafruit_BME280.h': 'Adafruit BME280 Library'
}


def BMP180(name='bmp'):
    """Create a BMP180 pressure/temperature sensor object.
    
    Example:
        setup.add_snippet(bmp.BMP180("bmp").begin())
        loop.add_snippet(bmp.readTemperature("temp"))
        loop.add_snippet(bmp.readPressure("pressure"))
    """
    headers.add('Wire.h')
    headers.add('Adafruit_BMP085.h')
    snippet = [f"Adafruit_BMP085 {name};\n"]

    def begin():
        snippet[0] += f"{name}.begin();\n"
        return ns

    def readTemperature(varname='temp'):
        snippet[0] += f"float {varname} = {name}.readTemperature();\n"
        return ns

    def readPressure(varname='pressure'):
        snippet[0] += f"int32_t {varname} = {name}.readPressure();\n"
        return ns

    def readAltitude(varname='altitude', sea_level_pressure=101325):
        snippet[0] += f"float {varname} = {name}.readAltitude({sea_level_pressure});\n"
        return ns

    def readSealevelPressure(altitude, varname='sealevel'):
        snippet[0] += f"int32_t {varname} = {name}.readSealevelPressure({altitude});\n"
        return ns

    def ret():
        return snippet[0]

    ns = SimpleNamespace(begin=begin, readTemperature=readTemperature,
                        readPressure=readPressure, readAltitude=readAltitude,
                        readSealevelPressure=readSealevelPressure, ret=ret)
    return ns


def BME280(name='bme', i2c_address=0x76):
    """Create a BME280 temperature/humidity/pressure sensor object.
    
    Args:
        name: Variable name
        i2c_address: I2C address (0x76 or 0x77)
    
    Example:
        setup.add_snippet(bmp.BME280("bme").begin())
        loop.add_snippet(bme.readTemperature("temp"))
        loop.add_snippet(bme.readHumidity("humidity"))
    """
    headers.add('Wire.h')
    headers.add('Adafruit_BME280.h')
    snippet = [f"Adafruit_BME280 {name};\n"]

    def begin():
        snippet[0] += f"{name}.begin({hex(i2c_address)});\n"
        return ns

    def readTemperature(varname='temp'):
        snippet[0] += f"float {varname} = {name}.readTemperature();\n"
        return ns

    def readPressure(varname='pressure'):
        snippet[0] += f"float {varname} = {name}.readPressure()/100.0F;\n"
        return ns

    def readHumidity(varname='humidity'):
        snippet[0] += f"float {varname} = {name}.readHumidity();\n"
        return ns

    def readAltitude(varname='altitude', sea_level_pressure=1013.25):
        snippet[0] += f"float {varname} = {name}.readAltitude({sea_level_pressure});\n"
        return ns

    def ret():
        return snippet[0]

    ns = SimpleNamespace(begin=begin, readTemperature=readTemperature,
                        readPressure=readPressure, readHumidity=readHumidity,
                        readAltitude=readAltitude, ret=ret)
    return ns
