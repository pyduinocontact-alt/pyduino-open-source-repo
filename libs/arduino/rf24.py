"""RF24 wireless communication helper (nRF24L01+)."""

from types import SimpleNamespace
from . import headers


def RF24(name, ce_pin, csn_pin):
    """Create an RF24 wireless module object.
    
    Args:
        name: Variable name
        ce_pin: CE (Chip Enable) pin
        csn_pin: CSN (Chip Select Not) pin
    
    Example:
        setup.add_snippet(rf.RF24("radio", 9, 10).begin())
        setup.add_snippet(radio.openWritingPipe("0xF0F0F0F0E1LL"))
        loop.add_snippet(radio.write("data", "sizeof(data)"))
    """
    headers.add('SPI.h')
    headers.add('nRF24L01.h')
    headers.add('RF24.h')
    snippet = [f"RF24 {name}({ce_pin},{csn_pin});\n"]

    def begin():
        snippet[0] += f"{name}.begin();\n"
        return ns

    def openWritingPipe(address):
        """Open pipe for writing.
        
        Args:
            address: 64-bit pipe address (e.g., "0xF0F0F0F0E1LL")
        """
        snippet[0] += f"{name}.openWritingPipe({address});\n"
        return ns

    def openReadingPipe(pipe_num, address):
        """Open pipe for reading.
        
        Args:
            pipe_num: Pipe number (1-5)
            address: 64-bit pipe address
        """
        snippet[0] += f"{name}.openReadingPipe({pipe_num},{address});\n"
        return ns

    def startListening():
        """Start listening for incoming data."""
        snippet[0] += f"{name}.startListening();\n"
        return ns

    def stopListening():
        """Stop listening."""
        snippet[0] += f"{name}.stopListening();\n"
        return ns

    def write(data, size):
        """Write data to radio.
        
        Args:
            data: Data variable or array name
            size: Size of data
        """
        snippet[0] += f"{name}.write(&{data},{size});\n"
        return ns

    def available(varname='avail'):
        """Check if data is available."""
        snippet[0] += f"bool {varname} = {name}.available();\n"
        return ns

    def read(data, size):
        """Read data from radio.
        
        Args:
            data: Variable to store data
            size: Size to read
        """
        snippet[0] += f"{name}.read(&{data},{size});\n"
        return ns

    def setPALevel(level):
        """Set power amplifier level.
        
        Args:
            level: RF24_PA_MIN, RF24_PA_LOW, RF24_PA_HIGH, RF24_PA_MAX
        """
        snippet[0] += f"{name}.setPALevel({level});\n"
        return ns

    def setDataRate(rate):
        """Set data rate.
        
        Args:
            rate: RF24_250KBPS, RF24_1MBPS, RF24_2MBPS
        """
        snippet[0] += f"{name}.setDataRate({rate});\n"
        return ns

    def setChannel(channel):
        """Set RF channel (0-125)."""
        snippet[0] += f"{name}.setChannel({channel});\n"
        return ns

    def ret():
        return snippet[0]

    ns = SimpleNamespace(begin=begin, openWritingPipe=openWritingPipe,
                        openReadingPipe=openReadingPipe, startListening=startListening,
                        stopListening=stopListening, write=write, available=available,
                        read=read, setPALevel=setPALevel, setDataRate=setDataRate,
                        setChannel=setChannel, ret=ret)
    return ns
