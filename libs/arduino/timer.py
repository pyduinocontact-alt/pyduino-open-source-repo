"""Timer interrupt helpers for Arduino."""

from types import SimpleNamespace
from . import headers


def TimerOne():
    """Create a Timer1 interrupt builder.
    
    Requires TimerOne library.
    
    Example:
        setup.add_snippet(timer.TimerOne().initialize(1000000))
        setup.add_snippet(timer.TimerOne().attachInterrupt("callback"))
    """
    headers.add('TimerOne.h')
    snippet = [""]

    def initialize(microseconds):
        """Initialize timer with period in microseconds."""
        snippet[0] += f"Timer1.initialize({microseconds});\n"
        return ns

    def attachInterrupt(callback):
        """Attach interrupt callback function."""
        snippet[0] += f"Timer1.attachInterrupt({callback});\n"
        return ns

    def detachInterrupt():
        """Detach interrupt."""
        snippet[0] += "Timer1.detachInterrupt();\n"
        return ns

    def start():
        """Start the timer."""
        snippet[0] += "Timer1.start();\n"
        return ns

    def stop():
        """Stop the timer."""
        snippet[0] += "Timer1.stop();\n"
        return ns

    def restart():
        """Restart the timer."""
        snippet[0] += "Timer1.restart();\n"
        return ns

    def setPeriod(microseconds):
        """Set timer period in microseconds."""
        snippet[0] += f"Timer1.setPeriod({microseconds});\n"
        return ns

    def pwm(pin, duty_cycle):
        """Set PWM output on pin (0-1023)."""
        snippet[0] += f"Timer1.pwm({pin},{duty_cycle});\n"
        return ns

    def ret():
        return snippet[0]

    ns = SimpleNamespace(initialize=initialize, attachInterrupt=attachInterrupt,
                        detachInterrupt=detachInterrupt, start=start, stop=stop,
                        restart=restart, setPeriod=setPeriod, pwm=pwm, ret=ret)
    return ns


def TimerThree():
    """Create a Timer3 interrupt builder (for Mega, etc.).
    
    Requires TimerThree library.
    """
    headers.add('TimerThree.h')
    snippet = [""]

    def initialize(microseconds):
        snippet[0] += f"Timer3.initialize({microseconds});\n"
        return ns

    def attachInterrupt(callback):
        snippet[0] += f"Timer3.attachInterrupt({callback});\n"
        return ns

    def detachInterrupt():
        snippet[0] += "Timer3.detachInterrupt();\n"
        return ns

    def start():
        snippet[0] += "Timer3.start();\n"
        return ns

    def stop():
        snippet[0] += "Timer3.stop();\n"
        return ns

    def restart():
        snippet[0] += "Timer3.restart();\n"
        return ns

    def setPeriod(microseconds):
        snippet[0] += f"Timer3.setPeriod({microseconds});\n"
        return ns

    def ret():
        return snippet[0]

    ns = SimpleNamespace(initialize=initialize, attachInterrupt=attachInterrupt,
                        detachInterrupt=detachInterrupt, start=start, stop=stop,
                        restart=restart, setPeriod=setPeriod, ret=ret)
    return ns
