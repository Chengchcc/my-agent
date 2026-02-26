"""
Calculator Skill - Python Implementation
Performs mathematical calculations.
"""


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


def power(a, b):
    return a ** b


def percentage(value, percentage):
    return (value * percentage) / 100


def run(operation=None, **kwargs):
    """
    Main entry point for the calculator skill.

    Args:
        operation: The operation to perform (add, subtract, multiply, divide, power, percentage)
        **kwargs: The operands for the operation (a, b or value, percentage)

    Returns:
        The result of the calculation
    """
    if not operation:
        return {
            "error": "No operation specified",
            "available_operations": ["add", "subtract", "multiply", "divide", "power", "percentage"]
        }

    operations = {
        "add": add,
        "subtract": subtract,
        "multiply": multiply,
        "divide": divide,
        "power": power,
        "percentage": percentage
    }

    if operation not in operations:
        return {
            "error": f"Unknown operation: {operation}",
            "available_operations": list(operations.keys())
        }

    try:
        func = operations[operation]
        result = func(**kwargs)
        return {
            "operation": operation,
            "inputs": kwargs,
            "result": result
        }
    except Exception as e:
        return {
            "error": str(e),
            "operation": operation
        }


def main():
    """Simple test function"""
    return {
        "name": "calculator",
        "version": "1.0.0",
        "test": add(2, 2)
    }
