"""SPI helper for snippet generation."""

from types import SimpleNamespace
from . import headers


def SPI():
    headers.add('SPI.h')
    snippet = [""]

    def begin():
        snippet[0] += "SPI.begin();\n"
        return ns

    def transfer(value, varname=None):
        if varname:
            snippet[0] += f"byte {varname} = SPI.transfer({value});\n"
        else:
            snippet[0] += f"SPI.transfer({value});\n"
        return ns

    def end():
        snippet[0] += "SPI.end();\n"
        return ns

    def ret():
        return snippet[0]

    ns = SimpleNamespace(begin=begin, transfer=transfer, end=end, ret=ret)
    return ns
