"""Stepper motor helper snippets."""

from types import SimpleNamespace
from . import headers


def stepper(name, steps_per_rev, pin1, pin2, pin3=None, pin4=None):
    """Create a stepper motor object.
    
    Args:
        name: Variable name for stepper
        steps_per_rev: Number of steps per revolution (e.g., 200)
        pin1, pin2, pin3, pin4: Control pins (2-pin or 4-pin mode)
    
    Example:
        setup.add_snippet(stepper.stepper("myStepper", 200, 8, 9, 10, 11))
        loop.add_snippet(myStepper.step(100))
    """
    headers.add('Stepper.h')
    
    if pin3 is not None and pin4 is not None:
        snippet = [f"Stepper {name}({steps_per_rev},{pin1},{pin2},{pin3},{pin4});\n"]
    else:
        snippet = [f"Stepper {name}({steps_per_rev},{pin1},{pin2});\n"]

    def setSpeed(rpm):
        snippet[0] += f"{name}.setSpeed({rpm});\n"
        return ns

    def step(steps):
        snippet[0] += f"{name}.step({steps});\n"
        return ns

    def ret():
        return snippet[0]

    ns = SimpleNamespace(setSpeed=setSpeed, step=step, ret=ret)
    return ns
