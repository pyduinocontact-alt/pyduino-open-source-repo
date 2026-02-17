"""Simple Arduino time helpers.

Provides small builders for `delay`, `millis`, and `micros` operations
that mirror the snippet-style API used in the other `libs/arduino` helpers.
"""

from types import SimpleNamespace


def delay(ms):
    snippet = [f"delay({ms});\n"]

    def ret():
        return snippet[0]

    return SimpleNamespace(ret=ret)


def millis(varname="t"):
    snippet = [f"unsigned long {varname} = millis();\n"]

    def ret():
        return snippet[0]

    return SimpleNamespace(ret=ret)


def micros(varname="t"):
    snippet = [f"unsigned long {varname} = micros();\n"]

    def ret():
        return snippet[0]

    return SimpleNamespace(ret=ret)
