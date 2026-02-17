"""Control flow structures (if, else, switch)"""

from types import SimpleNamespace


def if_statement(condition, body_snippets=None):
    """
    Create an if statement
    
    Args:
        condition: Condition to test (e.g., "x > 10", "buttonState == HIGH")
        body_snippets: Optional list of code snippets for if body
    
    Returns:
        SimpleNamespace with .ret(), .add(), and .else_() methods
    
    Example:
        check = control.if_statement("sensorValue > 500")
        check.add(pins.digital_write(13, "HIGH"))
        check.else_().add(pins.digital_write(13, "LOW"))
        loop.add_snippet(check)
    """
    if_body = body_snippets if body_snippets else []
    else_body = []
    elif_blocks = []
    
    def add(snippet):
        """Add a snippet to the if body"""
        if isinstance(snippet, str):
            if_body.append(snippet)
        elif hasattr(snippet, 'ret') and callable(snippet.ret):
            if_body.append(snippet.ret())
        else:
            raise TypeError(
                f"❌ Invalid snippet added to if_statement: {snippet} "
                f"(type: {type(snippet)})"
            )
        return ns


    
    def else_():
        """Start else block"""
        else_ns = SimpleNamespace()
        
        def else_add(snippet):
            if isinstance(snippet, str):
                else_body.append(snippet)
            elif hasattr(snippet, 'ret') and callable(snippet.ret):
                else_body.append(snippet.ret())
            else:
                raise TypeError(
                    f"❌ Invalid snippet added to else block: {snippet} "
                    f"(type: {type(snippet)})"
                )
            return else_ns


        
        else_ns.add = else_add
        return else_ns
    
    def elif_(condition):
        """Add else if block"""
        elif_body = []
        elif_ns = SimpleNamespace()
        
        def elif_add(snippet):
            if hasattr(snippet, 'ret') and callable(snippet.ret):
                elif_body.append(snippet.ret())
            else:
                elif_body.append(str(snippet))
            return elif_ns
        
        elif_ns.add = elif_add
        elif_blocks.append((condition, elif_body))
        return elif_ns
    
    def ret():
        code = f"if({condition}) {{\n"
        for snippet in if_body:
            lines = snippet.strip().split('\n')
            for line in lines:
                code += f"  {line}\n"
        code += "}"
        
        # Add elif blocks
        for elif_cond, elif_bod in elif_blocks:
            code += f" else if({elif_cond}) {{\n"
            for snippet in elif_bod:
                lines = snippet.strip().split('\n')
                for line in lines:
                    code += f"  {line}\n"
            code += "}"
        
        # Add else block
        if else_body:
            code += " else {\n"
            for snippet in else_body:
                lines = snippet.strip().split('\n')
                for line in lines:
                    code += f"  {line}\n"
            code += "}"
        
        return code
    
    ns = SimpleNamespace(ret=ret, add=add, else_=else_, elif_=elif_)
    return ns


def switch_case(variable, cases):
    """
    Create a switch-case statement
    
    Args:
        variable: Variable to switch on
        cases: Dictionary of {value: [snippets]} or list of tuples
    
    Returns:
        SimpleNamespace with .ret() method
    
    Example:
        menu = control.switch_case("command", {
            1: [serial.Serial().println('"Option 1"')],
            2: [serial.Serial().println('"Option 2"')],
            "default": [serial.Serial().println('"Unknown"')]
        })
        loop.add_snippet(menu)
    """
    def ret():
        code = f"switch({variable}) {{\n"
        
        for value, snippets in cases.items():
            if value == "default":
                code += "  default:\n"
            else:
                code += f"  case {value}:\n"
            
            for snippet in snippets:
                if hasattr(snippet, 'ret') and callable(snippet.ret):
                    text = snippet.ret()
                else:
                    text = str(snippet)
                lines = text.strip().split('\n')
                for line in lines:
                    code += f"    {line}\n"
            
            if value != "default":
                code += "    break;\n"
        
        code += "}"
        return code
    
    return SimpleNamespace(ret=ret)


def ternary(condition, true_value, false_value, result_var=None):
    """
    Create a ternary operator expression
    
    Args:
        condition: Condition to test
        true_value: Value if true
        false_value: Value if false
        result_var: Optional variable to assign to
    
    Example:
        # Assignment: ledState = (x > 5) ? HIGH : LOW;
        loop.add_snippet(control.ternary("x > 5", "HIGH", "LOW", "ledState"))
        
        # Expression: digitalWrite(13, (x > 5) ? HIGH : LOW);
        expr = control.ternary("x > 5", "HIGH", "LOW")
        loop.add_snippet(pins.digital_write(13, expr.expression()))
    """
    from . import variables
    
    if result_var:
        variables.declare(result_var, "int")
    
    def ret():
        expr = f"({condition}) ? {true_value} : {false_value}"
        if result_var:
            return f"{result_var} = {expr};"
        return expr + ";"
    
    def expression():
        """Return just the expression without semicolon"""
        return f"({condition}) ? {true_value} : {false_value}"
    
    return SimpleNamespace(ret=ret, expression=expression)
