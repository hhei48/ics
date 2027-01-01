# Import argument array
from sys import argv

def expo(n: int):
    """
    Recursive function for calculating the factorial of n

    Args:
        n (int): The n for n!

    Returns:
        int: The result of n!
    """
    # Base case
    if n==1:
        # Returns 1 because 1! = 1
        return 1
    # Recursively calls n = n x (n-1)!
    return n*expo(n-1)

# Get n via cli arguments
n=int(argv[1])
# Calculate n! using the expo function
result=expo(n)
# Prints the n!
print(f"{n}! = {result}")
