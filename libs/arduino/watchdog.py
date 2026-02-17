"""Watchdog timer helper for Arduino."""

from types import SimpleNamespace
from . import headers


def Watchdog():
    """Create a watchdog timer builder.
    
    Example:
        setup.add_snippet(watchdog.Watchdog().enable("WDTO_2S"))
        loop.add_snippet(watchdog.Watchdog().reset())
    """
    headers.add('avr/wdt.h')
    snippet = [""]

    def enable(timeout):
        """Enable watchdog with timeout.
        
        Args:
            timeout: Watchdog timeout constant
                WDTO_15MS, WDTO_30MS, WDTO_60MS, WDTO_120MS,
                WDTO_250MS, WDTO_500MS, WDTO_1S, WDTO_2S,
                WDTO_4S, WDTO_8S
        """
        snippet[0] += f"wdt_enable({timeout});\n"
        return ns

    def disable():
        snippet[0] += "wdt_disable();\n"
        return ns

    def reset():
        """Reset (feed) the watchdog timer."""
        snippet[0] += "wdt_reset();\n"
        return ns

    def ret():
        return snippet[0]

    ns = SimpleNamespace(enable=enable, disable=disable, reset=reset, ret=ret)
    return ns
