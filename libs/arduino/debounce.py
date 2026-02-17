"""Simple debounce snippet helper.

Generates a small loop-friendly snippet that implements a basic debounce
using `millis()` and a temporary `lastDebounceTime`.
"""

from types import SimpleNamespace


def debounce(pin, out_var='debounced', reading_var='reading', last_var='lastDebounceTime', interval=50):
    snippet = [
        f"int {out_var} = 0;\n"
        f"int {reading_var} = digitalRead({pin});\n"
        f"static int __lastState = HIGH;\n"
        f"static unsigned long {last_var} = 0;\n"
        f"if ({reading_var} != __lastState) {{ {last_var} = millis(); }}\n"
        f"if ((millis() - {last_var}) > {interval}) {{ {out_var} = {reading_var}; }}\n"
        f"__lastState = {reading_var};\n"
    ]

    def ret():
        return snippet[0]

    return SimpleNamespace(ret=ret)
