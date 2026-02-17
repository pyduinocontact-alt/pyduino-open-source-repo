"""Memory management helpers for Arduino."""

from types import SimpleNamespace


def freeMemory(varname='freeMem'):
    """Get free memory (RAM) available.
    
    Requires a helper function to be defined in sketch.
    
    Example:
        loop.add_snippet(memory.freeMemory("mem"))
    """
    snippet = [
        "// Free memory function\n"
        "extern int __heap_start, *__brkval;\n"
        "int freeMemory() {\n"
        "  int v;\n"
        "  return (int) &v - (__brkval == 0 ? (int) &__heap_start : (int) __brkval);\n"
        "}\n"
        f"int {varname} = freeMemory();\n"
    ]

    def ret():
        return snippet[0]

    return SimpleNamespace(ret=ret)


def progmem(name, data_type, values):
    """Store data in program memory (PROGMEM).
    
    Args:
        name: Variable name
        data_type: Data type (e.g., 'const char*', 'const int')
        values: Array values or string
    
    Example:
        setup.add_snippet(memory.progmem("message", "const char", '"Hello World"'))
    """
    snippet = [f"const {data_type} {name} PROGMEM = {values};\n"]

    def ret():
        return snippet[0]

    return SimpleNamespace(ret=ret)


def pgm_read_byte(address, varname='b'):
    """Read a byte from PROGMEM.
    
    Example:
        loop.add_snippet(memory.pgm_read_byte("&message[0]", "firstChar"))
    """
    snippet = [f"byte {varname} = pgm_read_byte({address});\n"]

    def ret():
        return snippet[0]

    return SimpleNamespace(ret=ret)


def pgm_read_word(address, varname='w'):
    """Read a word (2 bytes) from PROGMEM."""
    snippet = [f"word {varname} = pgm_read_word({address});\n"]

    def ret():
        return snippet[0]

    return SimpleNamespace(ret=ret)
