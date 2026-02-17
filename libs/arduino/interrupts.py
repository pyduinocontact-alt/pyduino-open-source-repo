
"""Interrupt helper for attachInterrupt snippets (simplified)."""

from types import SimpleNamespace


def attach(pin, handler, mode):
    snippet = [f"attachInterrupt(digitalPinToInterrupt({pin}), {handler}, {mode});\n"]

    def ret():
        return snippet[0]

    return SimpleNamespace(ret=ret)


def detach(pin):
    snippet = [f"detachInterrupt(digitalPinToInterrupt({pin}));\n"]

    def ret():
        return snippet[0]

    return SimpleNamespace(ret=ret)
