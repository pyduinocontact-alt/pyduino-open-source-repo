"""RTC helper using RTClib (DS3231/DS1307) (simplified)."""

from types import SimpleNamespace
from . import headers


def RTC():
    headers.add('RTClib.h')
    snippet = ["RTC_DS3231 rtc;\nrttemp();\nif(!rtc.begin()) { /* handle error */ }\n"]

    def now(varname='now'):
        snippet[0] += f"DateTime {varname} = rtc.now();\n"
        return ns

    def ret():
        return snippet[0]

    ns = SimpleNamespace(now=now, ret=ret)
    return ns
