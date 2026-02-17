"""DS18B20 temperature sensor helpers using OneWire and DallasTemperature."""

from types import SimpleNamespace
from . import headers


def sensor(name, pin, index=0):
    headers.add('OneWire.h')
    headers.add('DallasTemperature.h')
    snippet = [f"OneWire oneWire_{name}({pin});\nDallasTemperature sensors_{name}(&oneWire_{name});\nsensors_{name}.begin();\n"]

    def readC(varname='tempC'):
        snippet[0] += f"sensors_{name}.requestTemperatures();\nfloat {varname} = sensors_{name}.getTempCByIndex({index});\n"
        return ns

    def ret():
        return snippet[0]

    ns = SimpleNamespace(readC=readC, ret=ret)
    return ns
