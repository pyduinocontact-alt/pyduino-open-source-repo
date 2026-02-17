"""TFT display helper using Adafruit libraries."""

from types import SimpleNamespace
from . import headers


def TFT(name, cs_pin, dc_pin, rst_pin=-1):
    """Create a TFT display object (ST7735/ILI9341).
    
    Args:
        name: Variable name for display
        cs_pin: Chip select pin
        dc_pin: Data/command pin
        rst_pin: Reset pin (optional, -1 for no reset)
    
    Example:
        setup.add_snippet(tft.TFT("display", 10, 8, 9).begin())
        loop.add_snippet(display.fillScreen("ST77XX_BLACK"))
    """
    headers.add('Adafruit_GFX.h')
    headers.add('Adafruit_ST7735.h')
    
    if rst_pin == -1:
        snippet = [f"Adafruit_ST7735 {name} = Adafruit_ST7735({cs_pin},{dc_pin});\n"]
    else:
        snippet = [f"Adafruit_ST7735 {name} = Adafruit_ST7735({cs_pin},{dc_pin},{rst_pin});\n"]

    def begin():
        snippet[0] += f"{name}.initR(INITR_BLACKTAB);\n{name}.setRotation(1);\n"
        return ns

    def fillScreen(color):
        snippet[0] += f"{name}.fillScreen({color});\n"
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

    def setCursor(x, y):
        snippet[0] += f"{name}.setCursor({x},{y});\n"
        return ns

    def setTextColor(color):
        snippet[0] += f"{name}.setTextColor({color});\n"
        return ns

    def setTextSize(size):
        snippet[0] += f"{name}.setTextSize({size});\n"
        return ns

    def print(text):
        snippet[0] += f"{name}.print({text});\n"
        return ns

    def println(text):
        snippet[0] += f"{name}.println({text});\n"
        return ns

    def ret():
        return snippet[0]

    ns = SimpleNamespace(begin=begin, fillScreen=fillScreen, drawPixel=drawPixel,
                        drawLine=drawLine, drawRect=drawRect, fillRect=fillRect,
                        drawCircle=drawCircle, fillCircle=fillCircle,
                        setCursor=setCursor, setTextColor=setTextColor, 
                        setTextSize=setTextSize, print=print, println=println, ret=ret)
    return ns
