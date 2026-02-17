from types import SimpleNamespace


def pin(num, state="OUTPUT"):
    snippet = [f"pinMode({num},{state});\n"]

    def out(voltage="HIGH"):
        snippet[0] += f"digitalWrite({num},{voltage});\n"
        return ns

    def read(varname="value"):
        snippet[0] += f"{varname}=digitalRead({num});\n"
        return ns

    def in_(varname="value"):
        return read(varname)

    def ret():
        return snippet[0]

    ns = SimpleNamespace(out=out, read=read, in_=in_, ret=ret)
    return ns
