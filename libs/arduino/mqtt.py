"""Minimal PubSubClient (MQTT) snippet helper."""

from types import SimpleNamespace
from . import headers


def client(name='mqttClient', server='"broker.hivemq.com"', port=1883):
    headers.add('PubSubClient.h')
    snippet = [f"WiFiClient {name}WiFiClient;\nPubSubClient {name}({name}WiFiClient);\n{name}.setServer({server},{port});\n"]

    def ret():
        return snippet[0]

    return SimpleNamespace(ret=ret)
