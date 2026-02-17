"""Bitwise helpers for Arduino snippets."""


from types import SimpleNamespace


def bitSet(var, bit):
    snippet = [f"bitSet({var},{bit});\n"]

    def ret():
        return snippet[0]

    return SimpleNamespace(ret=ret)


def bitClear(var, bit):
    snippet = [f"bitClear({var},{bit});\n"]

    def ret():
        return snippet[0]

    return SimpleNamespace(ret=ret)


def bitReadVar(var, bit, varname='b'):
    snippet = [f"int {varname} = bitRead({var},{bit});\n"]

    def ret():
        return snippet[0]

    return SimpleNamespace(ret=ret)


def bitWriteVar(var, bit, value):
    snippet = [f"bitWrite({var},{bit},{value});\n"]

    def ret():
        return snippet[0]

    return SimpleNamespace(ret=ret)
