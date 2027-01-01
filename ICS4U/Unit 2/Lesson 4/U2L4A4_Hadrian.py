# Import argument array
from sys import argv

def parse_argv():
    """
    Parses the cli arguments

    Args: None

    Returns:
        int: The n from the user
    """
    # Check if it only has 1 argument
    if len(argv)!=2:
        # Terminate and raise error if not
        raise RuntimeError("please enter 1 argument")
    # Error catching
    try:
        # Try to convert it to a integer
        n=int(argv[1])
    # Not an integer
    except ValueError:
        # Terminate and raise the error ignoring the original one
        raise ValueError("please enter an integer") from None
    # Check if it is positive
    if not n>0:
        # Terminate and raise error if not
        raise ValueError("please enter a positive integer")
    # Returns n
    return n

def generate_pascal(n: int)->list:
    """
    Recursive function that generates a pascal triangle with n levels

    Args:
        n (int): The n in n levels

    Returns:
        list: The resulting pascal triangle
    """
    # Base case
    if n==1:
        # Returns the first level as pascal[1]
        return [None, [1]]
    # Get the previous triangles recursively
    pascal=generate_pascal(n-1)
    # Add the current one
    pascal.append([1])
    # Iterate through the core part of the triangle
    for i in range(1, n-1):
        # The current value is the sum of the preivous 2 in the previous row
        item=pascal[n-1][i-1]+pascal[n-1][i]
        # Add to the current level
        pascal[n].append(item)
    # Add the last 1
    pascal[n].append(1)
    # Returns the triangle
    return pascal

def print_pascal(pascal):
    """
    Prints the pascal triangle

    Args:
        pascal (list[list[int]]): The pascal triangle

    Returns: None
    """
    # Iterate through each level
    for level in pascal:
        # Ignore the first level
        if level==None:
            # Ignore the printing
            continue
        # Prints the current level nicely
        print(*level)

# Get n using the argv parsing function
n=parse_argv()
# Generate a n level pascal traingle recursively
pascal=generate_pascal(n)
# Print the title
print(f"Pascal triangle for {n} levels:")
# Print the pascal triangle
print_pascal(pascal)
