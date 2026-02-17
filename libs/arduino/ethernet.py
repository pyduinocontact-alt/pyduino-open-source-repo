"""Ethernet helper snippets for Arduino Ethernet shield."""

from types import SimpleNamespace
from . import headers


def begin(mac, ip=None):
    headers.add('Ethernet.h')
    if ip:
        snippet = [f"byte mac[] = {{ {mac} }};\nIPAddress ip({ip});\nEthernet.begin(mac, ip);\n"]
    else:
        snippet = [f"byte mac[] = {{ {mac} }};\nEthernet.begin(mac);\n"]

    def ret():
        return snippet[0]

    return SimpleNamespace(ret=ret)


def client_request(host, path, port=80):
    snippet = [f"EthernetClient client; if (client.connect({host},{port})) {{ client.print(\"GET \" + String({path}) + \" HTTP/1.1\\r\\nHost: \" + String({host}) + \"\\r\\nConnection: close\\r\\n\\r\\n\"); }}\n"]

    def ret():
        return snippet[0]

    return SimpleNamespace(ret=ret)
