"""I2C (Wire) snippet helpers."""

from . import headers


def Wire():
    # register Wire include
    headers.add('Wire.h')
    snippet = ""

    from types import SimpleNamespace
    snippet = [""]

    def begin():
        snippet[0] += "Wire.begin();\n"
        return ns

    def begin_transmission(addr):
        snippet[0] += f"Wire.beginTransmission({addr});\n"
        return ns

    def write(value):
        snippet[0] += f"Wire.write({value});\n"
        return ns

    def end_transmission():
        snippet[0] += "Wire.endTransmission();\n"
        return ns

    def request_from(addr, qty):
        snippet[0] += f"Wire.requestFrom({addr},{qty});\n"
        return ns

    def read(varname="v"):
        snippet[0] += f"int {varname} = Wire.read();\n"
        return ns

    def in_(varname="v"):
        return read(varname)

    def ret():
        return snippet[0]

    ns = SimpleNamespace(begin=begin, begin_transmission=begin_transmission, write=write,
                        end_transmission=end_transmission, request_from=request_from,
                        read=read, in_=in_, ret=ret)
    return ns
