"""Software Serial helper for additional serial ports."""

from types import SimpleNamespace
from . import headers


def SoftwareSerial(name, rx_pin, tx_pin):
    """Create a SoftwareSerial port.
    
    Args:
        name: Variable name for the serial port
        rx_pin: RX pin number
        tx_pin: TX pin number
    
    Example:
        setup.add_snippet(softserial.SoftwareSerial("mySerial", 10, 11).begin(9600))
        loop.add_snippet(mySerial.println('"Hello"'))
    """
    headers.add('SoftwareSerial.h')
    snippet = [f"SoftwareSerial {name}({rx_pin},{tx_pin});\n"]

    def begin(baud):
        snippet[0] += f"{name}.begin({baud});\n"
        return ns

    def print(value):
        snippet[0] += f"{name}.print({value});\n"
        return ns

    def println(value):
        snippet[0] += f"{name}.println({value});\n"
        return ns

    def read(varname='v'):
        snippet[0] += f"int {varname} = {name}.read();\n"
        return ns

    def available(varname='avail'):
        snippet[0] += f"int {varname} = {name}.available();\n"
        return ns

    def write(value):
        snippet[0] += f"{name}.write({value});\n"
        return ns

    def listen():
        snippet[0] += f"{name}.listen();\n"
        return ns

    def isListening(varname='listening'):
        snippet[0] += f"bool {varname} = {name}.isListening();\n"
        return ns

    def ret():
        return snippet[0]

    ns = SimpleNamespace(begin=begin, print=print, println=println, read=read,
                        available=available, write=write, listen=listen,
                        isListening=isListening, ret=ret)
    return ns
