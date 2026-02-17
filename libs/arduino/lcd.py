"""LiquidCrystal LCD helper snippets."""

from . import headers


def lcd(name, rs, enable, d4, d5, d6, d7):
    headers.add('LiquidCrystal.h')
    from types import SimpleNamespace
    snippet = [f"LiquidCrystal {name}({rs},{enable},{d4},{d5},{d6},{d7});\n{name}.begin(16,2);\n"]

    def print(text):
        snippet[0] += f"{name}.print({text});\n"
        return ns

    def setCursor(col, row):
        snippet[0] += f"{name}.setCursor({col},{row});\n"
        return ns

    def clear():
        snippet[0] += f"{name}.clear();\n"
        return ns

    def ret():
        return snippet[0]

    ns = SimpleNamespace(print=print, setCursor=setCursor, clear=clear, ret=ret)
    return ns
