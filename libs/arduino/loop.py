"""Loop builders for Arduino snippets.

Provides `for_loop` and `while_loop` builders that follow the project's
snippet-builder pattern: they return an object with `add_snippet(code,...)`
and `ret()` methods.
"""

def for_loop(init, condition, increment):
    """Create a `for` loop snippet.

    Example: `for_loop('int i=0', 'i<10', 'i++')`
    Produces: `for(int i=0;i<10;i++) {\n\t...\n}` via `.ret()`
    """
    from types import SimpleNamespace
    snippet = [f"for({init};{condition};{increment}) {{\n\t"]

    def add_snippet(code, indent="\n\t"):
        snippet[0] += code.replace("\n", indent)

    def ret():
        return snippet[0] + "\n}"

    return SimpleNamespace(add_snippet=add_snippet, ret=ret)


def while_loop(condition):
    """Create a `while` loop snippet.

    Example: `while_loop('digitalRead(2)==LOW')` produces
    `while(digitalRead(2)==LOW) {\n\t...\n}` via `.ret()`
    """
    from types import SimpleNamespace
    snippet = [f"while({condition}) {{\n\t"]

    def add_snippet(code, indent="\n\t"):
        snippet[0] += code.replace("\n", indent)

    def ret():
        return snippet[0] + "\n}"

    return SimpleNamespace(add_snippet=add_snippet, ret=ret)
