from types import SimpleNamespace


def pin(num):
    """Create an analog pin snippet builder (simplified).

    Returns a SimpleNamespace with methods: `write`, `read`, `in_`, `ret`.
    """
    snippet = [f"// analog pin {num}\n"]

    def write(value):
        snippet[0] += f"analogWrite({num},{value});\n"
        return ns

    def read(varname="value"):
        snippet[0] += f"{varname}=analogRead({num});\n"
        return ns

    def in_(varname="value"):
        return read(varname)

    def ret():
        return snippet[0]

    ns = SimpleNamespace(write=write, read=read, in_=in_, ret=ret)
    return ns
