"""OLED display helper using Adafruit SSD1306 library."""

from types import SimpleNamespace
from . import headers


def OLED(name, width=128, height=64, i2c_address=0x3C):
    """Create an OLED display object (SSD1306 via I2C).
    
    Args:
        name: Variable name for display
        width: Display width in pixels (128 or 96)
        height: Display height in pixels (64 or 32)
        i2c_address: I2C address (usually 0x3C or 0x3D)
    
    Example:
        setup.add_snippet(oled.OLED("display", 128, 64).begin())
        loop.add_snippet(display.clearDisplay())
        loop.add_snippet(display.print('"Hello"'))
    """
    headers.add('Wire.h')
    headers.add('Adafruit_GFX.h')
    headers.add('Adafruit_SSD1306.h')
    
    snippet = [f"Adafruit_SSD1306 {name}({width},{height},&Wire,-1);\n"]

    def begin():
        snippet[0] += f"{name}.begin(SSD1306_SWITCHCAPVCC,{hex(i2c_address)});\n{name}.clearDisplay();\n{name}.display();\n"
        return ns

    def clearDisplay():
        snippet[0] += f"{name}.clearDisplay();\n"
        return ns

    def display():
        """Update display with buffer contents."""
        snippet[0] += f"{name}.display();\n"
        return ns

    def setTextSize(size):
        snippet[0] += f"{name}.setTextSize({size});\n"
        return ns

    def setTextColor(color):
        snippet[0] += f"{name}.setTextColor({color});\n"
        return ns

    def setCursor(x, y):
        snippet[0] += f"{name}.setCursor({x},{y});\n"
        return ns

    def print(text):
        snippet[0] += f"{name}.print({text});\n"
        return ns

    def println(text):
        snippet[0] += f"{name}.println({text});\n"
        return ns

    def drawPixel(x, y, color):
        snippet[0] += f"{name}.drawPixel({x},{y},{color});\n"
        return ns

    def drawLine(x0, y0, x1, y1, color):
        snippet[0] += f"{name}.drawLine({x0},{y0},{x1},{y1},{color});\n"
        return ns

    def drawRect(x, y, w, h, color):
        snippet[0] += f"{name}.drawRect({x},{y},{w},{h},{color});\n"
        return ns

    def fillRect(x, y, w, h, color):
        snippet[0] += f"{name}.fillRect({x},{y},{w},{h},{color});\n"
        return ns

    def drawCircle(x, y, r, color):
        snippet[0] += f"{name}.drawCircle({x},{y},{r},{color});\n"
        return ns

    def fillCircle(x, y, r, color):
        snippet[0] += f"{name}.fillCircle({x},{y},{r},{color});\n"
        return ns

    def ret():
        return snippet[0]

    ns = SimpleNamespace(begin=begin, clearDisplay=clearDisplay, display=display,
                        setTextSize=setTextSize, setTextColor=setTextColor,
                        setCursor=setCursor, print=print, println=println,
                        drawPixel=drawPixel, drawLine=drawLine, drawRect=drawRect,
                        fillRect=fillRect, drawCircle=drawCircle, fillCircle=fillCircle,
                        ret=ret)
    return ns
