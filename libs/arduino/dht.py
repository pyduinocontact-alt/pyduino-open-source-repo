"""DHT sensor helper snippets (DHT11, DHT22 temperature/humidity sensors)."""

from types import SimpleNamespace
from . import headers


def DHT(name, pin, dht_type='DHT11'):
    """Create a DHT sensor object.
    
    Args:
        name: Variable name for sensor
        pin: Data pin number
        dht_type: Sensor type ('DHT11', 'DHT22', 'DHT21')
    
    Example:
        setup.add_snippet(dht.DHT("dht1", 2, 'DHT11'))
        loop.add_snippet(dht1.readTemperature("temp"))
        loop.add_snippet(dht1.readHumidity("humidity"))
    """
    headers.add('DHT.h')
    snippet = [f"DHT {name}({pin},{dht_type});\n{name}.begin();\n"]

    def readTemperature(varname='temp', celsius=True):
        if celsius:
            snippet[0] += f"float {varname} = {name}.readTemperature();\n"
        else:
            snippet[0] += f"float {varname} = {name}.readTemperature(true);\n"
        return ns

    def readHumidity(varname='humidity'):
        snippet[0] += f"float {varname} = {name}.readHumidity();\n"
        return ns

    def computeHeatIndex(temp_var, humidity_var, result_var='heatIndex', fahrenheit=False):
        snippet[0] += f"float {result_var} = {name}.computeHeatIndex({temp_var},{humidity_var},{str(fahrenheit).lower()});\n"
        return ns

    def ret():
        return snippet[0]

    ns = SimpleNamespace(readTemperature=readTemperature, readHumidity=readHumidity,
                        computeHeatIndex=computeHeatIndex, ret=ret)
    return ns
