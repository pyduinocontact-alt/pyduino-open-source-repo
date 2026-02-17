"""Loop constructs (for, while, etc.)"""

from types import SimpleNamespace


def for_loop(var_name, start, condition, increment, body_snippets=None):
    """
    Create a for loop
    
    Args:
        var_name: Loop variable name (e.g., "i", "brightness")
        start: Initial value (e.g., 0, "0")
        condition: Loop condition (e.g., "i < 10", "brightness <= 255")
        increment: Increment expression (e.g., "i++", "brightness += 5")
        body_snippets: Optional list of code snippets for loop body
    
    Returns:
        SimpleNamespace with .ret() and .add() methods
    
    Example:
        # Simple for loop
        fade_in = loops.for_loop("brightness", 0, "brightness <= 255", "brightness++")
        fade_in.add(pins.analog_write(9, "brightness"))
        fade_in.add(time.delay(10))
        loop.add_snippet(fade_in)
        
        # Or inline
        loop.add_snippet(loops.for_loop("i", 0, "i < 10", "i++", [
            serial.Serial().println('"Loop iteration"')
        ]))
    """
    from . import variables
    
    # Auto-declare loop variable
    variables.declare(var_name, "int", start)
    
    body = body_snippets if body_snippets else []
    
    def add(snippet):
        """Add a snippet to the loop body"""
        if hasattr(snippet, 'ret') and callable(snippet.ret):
            body.append(snippet.ret())
        else:
            body.append(str(snippet))
    
    def ret():
        loop_code = f"for(int {var_name} = {start}; {condition}; {increment}) {{\n"
        for snippet in body:
            # Indent each line
            lines = snippet.strip().split('\n')
            for line in lines:
                loop_code += f"  {line}\n"
        loop_code += "}"
        return loop_code
    
    return SimpleNamespace(ret=ret, add=add)


def while_loop(condition, body_snippets=None):
    """
    Create a while loop
    
    Args:
        condition: Loop condition (e.g., "x > 0", "digitalRead(2) == HIGH")
        body_snippets: Optional list of code snippets for loop body
    
    Example:
        button_wait = loops.while_loop("digitalRead(2) == LOW")
        button_wait.add(time.delay(10))
        setup.add_snippet(button_wait)
    """
    body = body_snippets if body_snippets else []
    
    def add(snippet):
        """Add a snippet to the loop body"""
        if hasattr(snippet, 'ret') and callable(snippet.ret):
            body.append(snippet.ret())
        else:
            body.append(str(snippet))
    
    def ret():
        loop_code = f"while({condition}) {{\n"
        for snippet in body:
            lines = snippet.strip().split('\n')
            for line in lines:
                loop_code += f"  {line}\n"
        loop_code += "}"
        return loop_code
    
    return SimpleNamespace(ret=ret, add=add)


def do_while_loop(condition, body_snippets=None):
    """
    Create a do-while loop
    
    Args:
        condition: Loop condition
        body_snippets: Optional list of code snippets for loop body
    
    Example:
        menu = loops.do_while_loop("choice != 'q'")
        menu.add(serial.Serial().println('"Enter command:"'))
        loop.add_snippet(menu)
    """
    body = body_snippets if body_snippets else []
    
    def add(snippet):
        """Add a snippet to the loop body"""
        if hasattr(snippet, 'ret') and callable(snippet.ret):
            body.append(snippet.ret())
        else:
            body.append(str(snippet))
    
    def ret():
        loop_code = "do {\n"
        for snippet in body:
            lines = snippet.strip().split('\n')
            for line in lines:
                loop_code += f"  {line}\n"
        loop_code += f"}} while({condition});"
        return loop_code
    
    return SimpleNamespace(ret=ret, add=add)
