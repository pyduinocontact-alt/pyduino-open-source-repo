
"""EEPROM helper snippets (simplified)."""

from types import SimpleNamespace
from . import headers


def read(addr, varname='v'):
    headers.add('EEPROM.h')
    snippet = [f"int {varname} = EEPROM.read({addr});\n"]

    def ret():
        return snippet[0]

    return SimpleNamespace(ret=ret)


def write(addr, value):
    from . import headers
    headers.add('EEPROM.h')
    snippet = [f"EEPROM.write({addr},{value});\n"]

    def ret():
        return snippet[0]

    return SimpleNamespace(ret=ret)
