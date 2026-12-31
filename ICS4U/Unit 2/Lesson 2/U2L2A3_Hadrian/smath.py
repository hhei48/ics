# Module: smath
# Name: Hadrian
# Class: ICS4U
# Date: 31/12/2026

def add(a, b):
    """
    Adds two numbers together

    Args:
        a (int/float): The first number
        b (int/ float): The second number

    Returns:
        int/float: The sum of a and b
    """
    return a+b

def subtract(a, b):
    """
    Subtract the second number from the first

    Args:
        a (int/float): The number to subtract from
        b (int/float): The number to subtract

    Returns:
        int/float: The difference of a and b
    """
    return a-b


def multiply(a, b):
    """
    Multiplies two numbers together

    Args:
        a (int/float): The first number
        b (int/float): The second number

    Returns:
        int/float: The product of a and b
    """
    return a*b


def divide(a, b):
    """
    Divide the first number by the second

    Args:
        a (int/float): The dividend
        b (int/float): The divisor

    Returns:
        float: The result of a divided by b
    """
    return a/b


def power(base, exponent):
    """
    Raises a base number to a given exponent

    Args:
        base (int/float): The base number
        exponent (int/float): The exponent

    Returns:
        int/float: The result of base the raised to the power of the exponent.
    """
    return base**exponent

if __name__ == "__main__":
    print(f"[TEST] Add = {add(1, 2)}")
    print(f"[TEST] Subtract = {subtract(3, 4)}")
    print(f"[TEST] Multiply = {multiply(5, 6)}")
    print(f"[TEST] Divide = {divide(7, 8)}")
    print(f"[TEST] Power = {power(9, 10)}")
