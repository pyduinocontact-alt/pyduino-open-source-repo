import re
from . import basics, headers

_output = ""

class Combine:
    def add_snippet(self, code):
        global _output
        _output += code

    def add_main(self):
        global _output
        _output += headers.ret()
        _output += basics.setup().ret()
        _output += "\n\n"
        _output += basics.loop().ret()

    def ret(self):
        return _output

    def run(self, file=None):
        global _output

        fixed_lines = []
        for line in _output.splitlines():
            stripped = line.lstrip()

            if stripped.startswith("#include") or stripped.startswith("#define"):
                fixed_lines.append(line)
            elif stripped.startswith("#"):
                fixed_lines.append("// " + stripped[1:])
            else:
                fixed_lines.append(line)

        return "\n".join(fixed_lines)
