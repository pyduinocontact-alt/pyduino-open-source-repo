"""Adafruit NeoPixel snippet helpers (simplified)."""

from types import SimpleNamespace
from . import headers


def NeoPixel(name, pin, count, type_flag='NEO_GRB + NEO_KHZ800'):
    headers.add('Adafruit_NeoPixel.h')
    snippet = [f"Adafruit_NeoPixel {name} = Adafruit_NeoPixel({count},{pin},{type_flag});\n{name}.begin();\n{name}.show();\n"]

    def setPixel(idx, r, g, b):
        snippet[0] += f"{name}.setPixelColor({idx},{name}.Color({r},{g},{b}));\n"
        return ns

    def show():
        snippet[0] += f"{name}.show();\n"
        return ns

    def ret():
        return snippet[0]

    ns = SimpleNamespace(setPixel=setPixel, show=show, ret=ret)
    return ns
