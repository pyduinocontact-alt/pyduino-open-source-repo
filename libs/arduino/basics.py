from types import SimpleNamespace

# stores generated Arduino code
_codes = "void setup() {\n\t"


def setup():
    def add_snippet(code, indent="\n\t"):
        global _codes
        # accept either a raw string or a builder object with `.ret()`
        if hasattr(code, 'ret') and callable(code.ret):
            code = code.ret()
        _codes += code.replace("\n", indent)

    def ret():
        return _codes + "\n}"

    return SimpleNamespace(add_snippet=add_snippet, ret=ret)


# stores generated Arduino code
_loop = "void loop() {\n\t"


def loop():
    def add_snippet(code, indent="\n\t"):
        global _loop
        # accept either a raw string or a builder object with `.ret()`
        if hasattr(code, 'ret') and callable(code.ret):
            code = code.ret()
        _loop += code.replace("\n", indent)

    def ret():
        return _loop + "\n}"

    return SimpleNamespace(add_snippet=add_snippet, ret=ret)
