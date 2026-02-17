"""Small Arduino math helper snippets."""


from types import SimpleNamespace


def map_val(value, in_min, in_max, out_min, out_max, varname='m'):
    snippet = [f"long {varname} = map({value},{in_min},{in_max},{out_min},{out_max});\n"]

    def ret():
        return snippet[0]

    return SimpleNamespace(ret=ret)


def constrain_val(x, a, b, varname='c'):
    snippet = [f"long {varname} = constrain({x},{a},{b});\n"]

    def ret():
        return snippet[0]

    return SimpleNamespace(ret=ret)
