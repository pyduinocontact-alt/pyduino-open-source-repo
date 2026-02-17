"""Ultrasonic sensor helper (HC-SR04) for distance measurement."""

from types import SimpleNamespace
from . import variables


def HCSR04(trig_pin, echo_pin):
    """Create an ultrasonic sensor snippet builder.
    
    Args:
        trig_pin: Trigger pin number
        echo_pin: Echo pin number
    
    Returns:
        SimpleNamespace with methods to measure distance
    
    Example:
        setup.add_snippet(ultrasonic.HCSR04(9, 10).setup())
        loop.add_snippet(ultrasonic.HCSR04(9, 10).readDistance("distance"))
    """
    snippet = [""]

    def setup():
        snippet[0] = f"pinMode({trig_pin},OUTPUT);\npinMode({echo_pin},INPUT);\n"
        return ns

    def readDistance(varname='distance', unit='cm'):
        """Read distance in cm or inches.
        
        Args:
            varname: Variable name to store distance
            unit: 'cm' for centimeters or 'in' for inches
        """
        variables.declare(varname, 'long')
        
        conversion = "58" if unit == 'cm' else "148"
        
        snippet[0] += (
            f"digitalWrite({trig_pin},LOW);\n"
            f"delayMicroseconds(2);\n"
            f"digitalWrite({trig_pin},HIGH);\n"
            f"delayMicroseconds(10);\n"
            f"digitalWrite({trig_pin},LOW);\n"
            f"long duration = pulseIn({echo_pin},HIGH);\n"
            f"{varname} = duration/{conversion};\n"
        )
        return ns

    def ret():
        return snippet[0]

    ns = SimpleNamespace(setup=setup, readDistance=readDistance, ret=ret)
    return ns
