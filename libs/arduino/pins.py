"""Pin mode and basic pin operations"""

from types import SimpleNamespace


def mode(pin, mode_type):
    """
    Set pin mode
    
    Args:
        pin: Pin number (int or str)
        mode_type: "INPUT", "OUTPUT", or "INPUT_PULLUP"
    
    Returns:
        SimpleNamespace with .ret() method
    
    Example:
        setup.add_snippet(pins.mode(13, "OUTPUT"))
        setup.add_snippet(pins.mode(2, "INPUT_PULLUP"))
    """
    def ret():
        return f"pinMode({pin}, {mode_type});"
    
    return SimpleNamespace(ret=ret)


def digital_write(pin, value):
    """
    Write digital value to pin
    
    Args:
        pin: Pin number
        value: "HIGH", "LOW", or variable name
    
    Example:
        loop.add_snippet(pins.digital_write(13, "HIGH"))
    """
    def ret():
        return f"digitalWrite({pin}, {value});"
    
    return SimpleNamespace(ret=ret)


def digital_read(pin, var_name):
    """
    Read digital value from pin
    
    Args:
        pin: Pin number
        var_name: Variable to store result
    
    Example:
        loop.add_snippet(pins.digital_read(2, "buttonState"))
    """
    from . import variables
    variables.declare(var_name, "int")
    
    def ret():
        return f"{var_name} = digitalRead({pin});"
    
    return SimpleNamespace(ret=ret)


def analog_write(pin, value):
    """
    Write PWM value to pin (0-255)
    
    Args:
        pin: Pin number (must support PWM: 3, 5, 6, 9, 10, 11 on Uno)
        value: 0-255 or variable name
    
    Example:
        loop.add_snippet(pins.analog_write(9, 128))
        loop.add_snippet(pins.analog_write(9, "brightness"))
    """
    def ret():
        return f"analogWrite({pin}, {value});"
    
    return SimpleNamespace(ret=ret)


def analog_read(pin, var_name):
    """
    Read analog value from pin (0-1023)
    
    Args:
        pin: Analog pin number (0-5 on Uno)
        var_name: Variable to store result
    
    Example:
        loop.add_snippet(pins.analog_read(0, "sensorValue"))
    """
    from . import variables
    variables.declare(var_name, "int")
    
    def ret():
        return f"{var_name} = analogRead(A{pin});"
    
    return SimpleNamespace(ret=ret)
