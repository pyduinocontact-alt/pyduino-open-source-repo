"""SIM (GSM) helper snippets for SIM800/900 modules.

Provides a small builder that emits SoftwareSerial setup and simple SMS send
snippets. This is a lightweight convenience layer for generated sketches.
"""

from types import SimpleNamespace
from . import headers


def SIM(rx_pin, tx_pin, baud=9600, name='sim'):
    headers.add('SoftwareSerial.h')
    snippet = [f"SoftwareSerial {name}({rx_pin},{tx_pin});\n{name}.begin({baud});\n"]

    def send_sms(number, text):
        snippet[0] += f"{name}.println(\"AT+CMGF=1\");\n"
        snippet[0] += f"{name}.print(\"AT+CMGS=\"\"\"{number}\"\"\"\r\");\n"
        snippet[0] += f"{name}.print({text});\n"
        snippet[0] += f"{name}.write(26); // CTRL+Z to send SMS\n"
        return ns

    def ret():
        return snippet[0]

    ns = SimpleNamespace(send_sms=send_sms, ret=ret)
    return ns
