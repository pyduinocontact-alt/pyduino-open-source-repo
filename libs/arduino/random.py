"""Random helper snippets for Arduino."""


from types import SimpleNamespace


def seed(val):
    snippet = [f"randomSeed({val});\n"]

    def ret():
        return snippet[0]

    return SimpleNamespace(ret=ret)


def random_max(maxval, varname='r'):
    snippet = [f"long {varname} = random({maxval});\n"]

    def ret():
        return snippet[0]

    return SimpleNamespace(ret=ret)


def random_range(minval, maxval, varname='r'):
    snippet = [f"long {varname} = random({minval},{maxval});\n"]

    def ret():
        return snippet[0]

    return SimpleNamespace(ret=ret)
