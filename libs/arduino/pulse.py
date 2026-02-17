"""Pulse helpers (pulseIn) for Arduino snippets."""

from types import SimpleNamespace


def pulseIn(pin, value, timeout=None, varname='d'):
    if timeout is None:
        snippet = [f"unsigned long {varname} = pulseIn({pin},{value});\n"]
    else:
        snippet = [f"unsigned long {varname} = pulseIn({pin},{value},{timeout});\n"]

    def ret():
        return snippet[0]

    return SimpleNamespace(ret=ret)
