"""Keypad helper for 4x4 and 4x3 matrix keypads."""

from types import SimpleNamespace
from . import headers


def Keypad4x4(name='keypad', row_pins=None, col_pins=None):
    """Create a 4x4 keypad object (0-9, A-D, *, #).
    
    Args:
        name: Variable name for keypad
        row_pins: List of 4 row pins [r1, r2, r3, r4]
        col_pins: List of 4 column pins [c1, c2, c3, c4]
    
    Example:
        setup.add_snippet(keypad.Keypad4x4("kpd", [9,8,7,6], [5,4,3,2]).setup())
        loop.add_snippet(kpd.getKey("key"))
    """
    headers.add('Keypad.h')
    
    if row_pins is None:
        row_pins = [9, 8, 7, 6]
    if col_pins is None:
        col_pins = [5, 4, 3, 2]
    
    rows_str = ', '.join(map(str, row_pins))
    cols_str = ', '.join(map(str, col_pins))
    
    snippet = [
        f"const byte ROWS = 4;\n"
        f"const byte COLS = 4;\n"
        f"char hexaKeys[ROWS][COLS] = {{\n"
        f"  {{'1','2','3','A'}},\n"
        f"  {{'4','5','6','B'}},\n"
        f"  {{'7','8','9','C'}},\n"
        f"  {{'*','0','#','D'}}\n"
        f"}};\n"
        f"byte rowPins[ROWS] = {{{rows_str}}};\n"
        f"byte colPins[COLS] = {{{cols_str}}};\n"
        f"Keypad {name} = Keypad(makeKeymap(hexaKeys), rowPins, colPins, ROWS, COLS);\n"
    ]

    def setup():
        """Setup is automatic with Keypad library."""
        return ns

    def getKey(varname='key'):
        """Read a key press.
        
        Returns:
            char variable with pressed key, or NO_KEY if nothing pressed
        """
        snippet[0] += f"char {varname} = {name}.getKey();\n"
        return ns

    def waitForKey(varname='key'):
        """Wait for a key press (blocking).
        
        Returns:
            char variable with pressed key
        """
        snippet[0] += f"char {varname} = {name}.waitForKey();\n"
        return ns

    def getState(varname='state'):
        """Get current keypad state.
        
        Returns:
            KeyState (IDLE, PRESSED, HOLD, RELEASED)
        """
        snippet[0] += f"KeyState {varname} = {name}.getState();\n"
        return ns

    def isPressed(key, varname='pressed'):
        """Check if specific key is pressed.
        
        Args:
            key: Key character to check (e.g., '5', 'A')
        """
        snippet[0] += f"bool {varname} = ({name}.getKey() == '{key}');\n"
        return ns

    def ret():
        return snippet[0]

    ns = SimpleNamespace(setup=setup, getKey=getKey, waitForKey=waitForKey,
                        getState=getState, isPressed=isPressed, ret=ret)
    return ns


def Keypad4x3(name='keypad', row_pins=None, col_pins=None):
    """Create a 4x3 keypad object (0-9, *, #).
    
    Args:
        name: Variable name for keypad
        row_pins: List of 4 row pins [r1, r2, r3, r4]
        col_pins: List of 3 column pins [c1, c2, c3]
    
    Example:
        setup.add_snippet(keypad.Keypad4x3("kpd", [9,8,7,6], [5,4,3]).setup())
        loop.add_snippet(kpd.getKey("key"))
    """
    headers.add('Keypad.h')
    
    if row_pins is None:
        row_pins = [9, 8, 7, 6]
    if col_pins is None:
        col_pins = [5, 4, 3]
    
    rows_str = ', '.join(map(str, row_pins))
    cols_str = ', '.join(map(str, col_pins))
    
    snippet = [
        f"const byte ROWS = 4;\n"
        f"const byte COLS = 3;\n"
        f"char keys[ROWS][COLS] = {{\n"
        f"  {{'1','2','3'}},\n"
        f"  {{'4','5','6'}},\n"
        f"  {{'7','8','9'}},\n"
        f"  {{'*','0','#'}}\n"
        f"}};\n"
        f"byte rowPins[ROWS] = {{{rows_str}}};\n"
        f"byte colPins[COLS] = {{{cols_str}}};\n"
        f"Keypad {name} = Keypad(makeKeymap(keys), rowPins, colPins, ROWS, COLS);\n"
    ]

    def setup():
        """Setup is automatic with Keypad library."""
        return ns

    def getKey(varname='key'):
        """Read a key press."""
        snippet[0] += f"char {varname} = {name}.getKey();\n"
        return ns

    def waitForKey(varname='key'):
        """Wait for a key press (blocking)."""
        snippet[0] += f"char {varname} = {name}.waitForKey();\n"
        return ns

    def getState(varname='state'):
        """Get current keypad state."""
        snippet[0] += f"KeyState {varname} = {name}.getState();\n"
        return ns

    def isPressed(key, varname='pressed'):
        """Check if specific key is pressed."""
        snippet[0] += f"bool {varname} = ({name}.getKey() == '{key}');\n"
        return ns

    def ret():
        return snippet[0]

    ns = SimpleNamespace(setup=setup, getKey=getKey, waitForKey=waitForKey,
                        getState=getState, isPressed=isPressed, ret=ret)
    return ns


def CustomKeypad(name='keypad', rows=4, cols=4, key_map=None, row_pins=None, col_pins=None):
    """Create a custom keypad with any layout.
    
    Args:
        name: Variable name for keypad
        rows: Number of rows
        cols: Number of columns
        key_map: 2D list of characters for key layout
        row_pins: List of row pins
        col_pins: List of column pins
    
    Example:
        custom_keys = [
            ['A', 'B', 'C'],
            ['D', 'E', 'F'],
            ['G', 'H', 'I']
        ]
        setup.add_snippet(keypad.CustomKeypad("kpd", 3, 3, custom_keys, [9,8,7], [6,5,4]))
    """
    headers.add('Keypad.h')
    
    if key_map is None:
        # Default 4x4
        key_map = [
            ['1','2','3','A'],
            ['4','5','6','B'],
            ['7','8','9','C'],
            ['*','0','#','D']
        ]
    
    if row_pins is None:
        row_pins = list(range(9, 9-rows, -1))
    if col_pins is None:
        col_pins = list(range(9-rows, 9-rows-cols, -1))
    
    # Build key_map string
    keymap_str = "{\n"
    for row in key_map:
        keymap_str += "  {" + ','.join(f"'{k}'" for k in row) + "},\n"
    keymap_str += "}"
    
    rows_str = ', '.join(map(str, row_pins))
    cols_str = ', '.join(map(str, col_pins))
    
    snippet = [
        f"const byte ROWS = {rows};\n"
        f"const byte COLS = {cols};\n"
        f"char customKeys[ROWS][COLS] = {keymap_str};\n"
        f"byte rowPins[ROWS] = {{{rows_str}}};\n"
        f"byte colPins[COLS] = {{{cols_str}}};\n"
        f"Keypad {name} = Keypad(makeKeymap(customKeys), rowPins, colPins, ROWS, COLS);\n"
    ]

    def setup():
        return ns

    def getKey(varname='key'):
        snippet[0] += f"char {varname} = {name}.getKey();\n"
        return ns

    def waitForKey(varname='key'):
        snippet[0] += f"char {varname} = {name}.waitForKey();\n"
        return ns

    def ret():
        return snippet[0]

    ns = SimpleNamespace(setup=setup, getKey=getKey, waitForKey=waitForKey, ret=ret)
    return ns
