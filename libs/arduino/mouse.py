"""Mouse library for Arduino Leonardo/Micro USB HID."""

from types import SimpleNamespace
from . import headers


def Mouse():
    """Create a Mouse HID interface builder.
    
    Only works on boards with native USB (Leonardo, Micro, Due, etc.)
    
    Example:
        setup.add_snippet(mouse.Mouse().begin())
        loop.add_snippet(mouse.Mouse().move(10, 0))
    """
    headers.add('Mouse.h')
    snippet = [""]

    def begin():
        snippet[0] += "Mouse.begin();\n"
        return ns

    def end():
        snippet[0] += "Mouse.end();\n"
        return ns

    def move(x, y, wheel=0):
        snippet[0] += f"Mouse.move({x},{y},{wheel});\n"
        return ns

    def press(button='MOUSE_LEFT'):
        """Press mouse button.
        
        Args:
            button: 'MOUSE_LEFT', 'MOUSE_RIGHT', 'MOUSE_MIDDLE', or 'MOUSE_ALL'
        """
        snippet[0] += f"Mouse.press({button});\n"
        return ns

    def release(button='MOUSE_LEFT'):
        snippet[0] += f"Mouse.release({button});\n"
        return ns

    def click(button='MOUSE_LEFT'):
        snippet[0] += f"Mouse.click({button});\n"
        return ns

    def isPressed(button='MOUSE_LEFT', varname='pressed'):
        snippet[0] += f"bool {varname} = Mouse.isPressed({button});\n"
        return ns

    def ret():
        return snippet[0]

    ns = SimpleNamespace(begin=begin, end=end, move=move, press=press,
                        release=release, click=click, isPressed=isPressed, ret=ret)
    return ns
