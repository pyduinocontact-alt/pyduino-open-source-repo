"""Simple Serial builder for snippet generation (simplified)."""

from types import SimpleNamespace


def Serial():
    snippet = [""]

    def begin(baud):
        snippet[0] += f"Serial.begin({baud});\n"
        return ns

    def print(value):
        snippet[0] += f"Serial.print({value});\n"
        return ns

    def println(value):
        snippet[0] += f"Serial.println({value});\n"
        return ns

    def read(varname="v"):
        snippet[0] += f"int {varname} = Serial.read();\n"
        return ns

    def in_(varname="v"):
        return read(varname)

    def ret():
        return snippet[0]

    ns = SimpleNamespace(begin=begin, print=print, println=println, read=read, in_=in_, ret=ret)
    return ns
