"""Simple WiFi helpers for Arduino (ESP/WiFi boards) (simplified)."""

from types import SimpleNamespace
from . import headers


def begin(ssid, password):
    headers.add('WiFi.h')
    snippet = [f"WiFi.begin({ssid},{password});\nwhile (WiFi.status() != WL_CONNECTED) {{ delay(500); }}\n"]

    def ret():
        return snippet[0]

    return SimpleNamespace(ret=ret)


def localIP(varname='ip'):
    from . import headers
    headers.add('WiFi.h')
    snippet = [f"IPAddress {varname} = WiFi.localIP();\n"]

    def ret():
        return snippet[0]

    return SimpleNamespace(ret=ret)
