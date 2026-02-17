"""Keyboard library for Arduino Leonardo/Micro USB HID."""

from types import SimpleNamespace
from . import headers


def Keyboard():
    """Create a Keyboard HID interface builder.
    
    Only works on boards with native USB (Leonardo, Micro, Due, etc.)
    
    Example:
        setup.add_snippet(keyboard.Keyboard().begin())
        loop.add_snippet(keyboard.Keyboard().print('"Hello"'))
    """
    headers.add('Keyboard.h')
    snippet = [""]

    def begin():
        snippet[0] += "Keyboard.begin();\n"
        return ns

    def end():
        snippet[0] += "Keyboard.end();\n"
        return ns

    def write(char_or_key):
        snippet[0] += f"Keyboard.write({char_or_key});\n"
        return ns

    def press(key):
        snippet[0] += f"Keyboard.press({key});\n"
        return ns

    def release(key):
        snippet[0] += f"Keyboard.release({key});\n"
        return ns

    def releaseAll():
        snippet[0] += "Keyboard.releaseAll();\n"
        return ns

    def print(text):
        snippet[0] += f"Keyboard.print({text});\n"
        return ns

    def println(text):
        snippet[0] += f"Keyboard.println({text});\n"
        return ns

    def ret():
        return snippet[0]

    ns = SimpleNamespace(begin=begin, end=end, write=write, press=press, 
                        release=release, releaseAll=releaseAll, 
                        print=print, println=println, ret=ret)
    return ns
