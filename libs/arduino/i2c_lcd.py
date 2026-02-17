"""I2C LCD helper using LiquidCrystal_I2C library."""

from types import SimpleNamespace
from . import headers


def lcd_i2c(name, address=0x27, cols=16, rows=2):
    headers.add('LiquidCrystal_I2C.h')
    snippet = [f"LiquidCrystal_I2C {name}({hex(address)},{cols},{rows});\n{name}.init();\n{name}.backlight();\n"]

    def print(text):
        snippet[0] += f"{name}.print({text});\n"
        return ns

    def clear():
        snippet[0] += f"{name}.clear();\n"
        return ns

    def setCursor(col, row):
        snippet[0] += f"{name}.setCursor({col},{row});\n"
        return ns

    def ret():
        return snippet[0]

    ns = SimpleNamespace(print=print, clear=clear, setCursor=setCursor, ret=ret)
    return ns
