"""Variable declaration helper for Arduino sketches.

Tracks variable declarations to avoid redeclarations and ensures proper typing.
"""

from types import SimpleNamespace

# Global variable tracking
_variables = {}
_declarations = []


def declare(name, var_type="int", initial_value=None):
    """Declare a variable with optional initial value.
    
    Args:
        name: Variable name
        var_type: C++ type (int, float, bool, String, etc.)
        initial_value: Optional initial value (as string)
    
    Returns:
        SimpleNamespace with ret() method (for consistency)
    """
    if name not in _variables:
        _variables[name] = var_type
        if initial_value is not None:
            _declarations.append(f"{var_type} {name} = {initial_value};\n")
        else:
            # Default initialization for some types
            if var_type == "String":
                _declarations.append(f"{var_type} {name} = \"\";\n")
            elif var_type in ["int", "long", "unsigned long", "byte", "short"]:
                _declarations.append(f"{var_type} {name} = 0;\n")
            elif var_type == "float" or var_type == "double":
                _declarations.append(f"{var_type} {name} = 0.0;\n")
            elif var_type == "bool" or var_type == "boolean":
                _declarations.append(f"{var_type} {name} = false;\n")
            else:
                # For custom types, don't initialize
                _declarations.append(f"{var_type} {name};\n")
    
    snippet = [f"// Variable {name} declared as {var_type}\n"]
    
    def ret():
        return snippet[0]
    
    return SimpleNamespace(ret=ret)


def get_declarations():
    """Get all variable declarations as a single string."""
    return "".join(_declarations)


def clear():
    """Clear all tracked variables (use between sketches)."""
    global _variables, _declarations
    _variables = {}
    _declarations = []


def exists(name):
    """Check if a variable has been declared."""
    return name in _variables


def get_type(name):
    """Get the type of a declared variable."""
    return _variables.get(name, None)
