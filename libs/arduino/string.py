"""String manipulation helper functions for Arduino."""

from types import SimpleNamespace
from . import variables


def String(name, initial_value='""'):
    """Create and manipulate Arduino String objects.
    
    Args:
        name: Variable name
        initial_value: Initial string value (default empty string)
    
    Example:
        setup.add_snippet(string.String("message", '"Hello"'))
        loop.add_snippet(message.concat('" World"'))
    """
    variables.declare(name, "String", initial_value)
    snippet = [f"// String {name} operations\n"]

    def concat(text):
        snippet[0] += f"{name}.concat({text});\n"
        return ns

    def length(varname='len'):
        snippet[0] += f"int {varname} = {name}.length();\n"
        return ns

    def charAt(index, varname='ch'):
        snippet[0] += f"char {varname} = {name}.charAt({index});\n"
        return ns

    def substring(start, end=None, result_var='substr'):
        if end is None:
            snippet[0] += f"String {result_var} = {name}.substring({start});\n"
        else:
            snippet[0] += f"String {result_var} = {name}.substring({start},{end});\n"
        return ns

    def indexOf(search_str, varname='pos', from_index=0):
        if from_index == 0:
            snippet[0] += f"int {varname} = {name}.indexOf({search_str});\n"
        else:
            snippet[0] += f"int {varname} = {name}.indexOf({search_str},{from_index});\n"
        return ns

    def replace(find, replace_with):
        snippet[0] += f"{name}.replace({find},{replace_with});\n"
        return ns

    def toUpperCase():
        snippet[0] += f"{name}.toUpperCase();\n"
        return ns

    def toLowerCase():
        snippet[0] += f"{name}.toLowerCase();\n"
        return ns

    def trim():
        snippet[0] += f"{name}.trim();\n"
        return ns

    def startsWith(prefix, varname='result'):
        snippet[0] += f"bool {varname} = {name}.startsWith({prefix});\n"
        return ns

    def endsWith(suffix, varname='result'):
        snippet[0] += f"bool {varname} = {name}.endsWith({suffix});\n"
        return ns

    def toInt(varname='num'):
        snippet[0] += f"int {varname} = {name}.toInt();\n"
        return ns

    def toFloat(varname='num'):
        snippet[0] += f"float {varname} = {name}.toFloat();\n"
        return ns

    def ret():
        return snippet[0]

    ns = SimpleNamespace(concat=concat, length=length, charAt=charAt,
                        substring=substring, indexOf=indexOf, replace=replace,
                        toUpperCase=toUpperCase, toLowerCase=toLowerCase,
                        trim=trim, startsWith=startsWith, endsWith=endsWith,
                        toInt=toInt, toFloat=toFloat, ret=ret)
    return ns


def char_array(name, size, initial_value=None):
    """Create a character array.
    
    Args:
        name: Variable name
        size: Array size
        initial_value: Optional initial string value
    
    Example:
        setup.add_snippet(string.char_array("buffer", 64))
    """
    if initial_value:
        variables.declare(name, f"char[{size}]", initial_value)
        snippet = [f"// Char array {name}[{size}]\n"]
    else:
        snippet = [f"char {name}[{size}];\n"]

    def ret():
        return snippet[0]

    return SimpleNamespace(ret=ret)
