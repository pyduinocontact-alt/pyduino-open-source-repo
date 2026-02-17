"""Servo snippet helpers."""

from types import SimpleNamespace
from . import headers


def servo(name, pin):
    headers.add('Servo.h')
    snippet = [f"Servo {name};\n{name}.attach({pin});\n"]

    def write(angle):
        snippet[0] += f"{name}.write({angle});\n"
        return ns

    def detach():
        snippet[0] += f"{name}.detach();\n"
        return ns

    def ret():
        return snippet[0]

    ns = SimpleNamespace(write=write, detach=detach, ret=ret)
    return ns
