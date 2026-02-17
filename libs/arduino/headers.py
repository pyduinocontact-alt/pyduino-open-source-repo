"""Manage Arduino header includes for generated snippets.

Helpers call `add(header)` to register a required `#include` line.
`ret()` returns the sorted include lines followed by a blank line.
"""

_headers = set()

def add(header):
    if not header.startswith("#include"):
        header = f"#include <{header}>"
    _headers.add(header)

def ret():
    if not _headers:
        return ""
    return "\n".join(sorted(_headers)) + "\n\n"
