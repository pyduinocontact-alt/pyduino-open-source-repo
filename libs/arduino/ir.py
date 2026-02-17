"""IR remote control helper using IRremote library."""

from types import SimpleNamespace
from . import headers


def IRReceiver(name, pin):
    """Create an IR receiver object.
    
    Args:
        name: Variable name for receiver
        pin: IR receiver pin number
    
    Example:
        setup.add_snippet(ir.IRReceiver("irrecv", 11).begin())
        loop.add_snippet(irrecv.decode("results"))
    """
    headers.add('IRremote.h')
    snippet = [f"IRrecv {name}({pin});\ndecode_results results;\n"]

    def begin():
        snippet[0] += f"{name}.enableIRIn();\n"
        return ns

    def decode(result_var='results'):
        """Decode received IR signal.
        
        Returns true if signal decoded successfully.
        """
        snippet[0] += (
            f"if({name}.decode(&{result_var})) {{\n"
            f"  // Process {result_var}.value\n"
            f"  {name}.resume();\n"
            f"}}\n"
        )
        return ns

    def resume():
        """Resume receiving after decode."""
        snippet[0] += f"{name}.resume();\n"
        return ns

    def ret():
        return snippet[0]

    ns = SimpleNamespace(begin=begin, decode=decode, resume=resume, ret=ret)
    return ns


def IRSender(name):
    """Create an IR sender object.
    
    Args:
        name: Variable name for sender
    
    Example:
        setup.add_snippet(ir.IRSender("irsend"))
        loop.add_snippet(irsend.sendNEC(0x20DF10EF, 32))
    """
    headers.add('IRremote.h')
    snippet = [f"IRsend {name};\n"]

    def sendNEC(code, bits=32):
        """Send NEC protocol code."""
        snippet[0] += f"{name}.sendNEC({hex(code) if isinstance(code, int) else code},{bits});\n"
        return ns

    def sendSony(code, bits=12):
        """Send Sony protocol code."""
        snippet[0] += f"{name}.sendSony({hex(code) if isinstance(code, int) else code},{bits});\n"
        return ns

    def sendRC5(code, bits=12):
        """Send RC5 protocol code."""
        snippet[0] += f"{name}.sendRC5({hex(code) if isinstance(code, int) else code},{bits});\n"
        return ns

    def sendRC6(code, bits=20):
        """Send RC6 protocol code."""
        snippet[0] += f"{name}.sendRC6({hex(code) if isinstance(code, int) else code},{bits});\n"
        return ns

    def sendRaw(data, length, freq=38):
        """Send raw timing data.
        
        Args:
            data: Array name containing timing data
            length: Number of elements in array
            freq: Carrier frequency in kHz
        """
        snippet[0] += f"{name}.sendRaw({data},{length},{freq});\n"
        return ns

    def ret():
        return snippet[0]

    ns = SimpleNamespace(sendNEC=sendNEC, sendSony=sendSony, sendRC5=sendRC5,
                        sendRC6=sendRC6, sendRaw=sendRaw, ret=ret)
    return ns
