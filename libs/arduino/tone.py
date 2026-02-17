"""Tone helpers for Arduino snippets (simplified)."""

from types import SimpleNamespace


def tone(pin, freq, duration=None):
    if duration is None:
        snippet = [f"tone({pin},{freq});\n"]
    else:
        snippet = [f"tone({pin},{freq},{duration});\n"]

    def ret():
        return snippet[0]

    return SimpleNamespace(ret=ret)


def noTone(pin):
    snippet = [f"noTone({pin});\n"]

    def ret():
        return snippet[0]

    return SimpleNamespace(ret=ret)
