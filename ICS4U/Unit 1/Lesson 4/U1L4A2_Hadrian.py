# The array sample data
samples=[
    # list: int, float, str, bool
    [1, 2.3, "cache", [False, 9.9]],
    # Single
    'A',
    # Dict + 4
    {
        4547: 'Donald',
        "has_phone_brand": True,
        6.1: 80,
        "carrier_price": 47.45 
    },
    # Set
    {67, "skibidi"},
    # Tuple
    ("RTOS", True, -999999999)
]

# A dictionary to check if the datatype is iteratable
is_enumerable={
    int: False,
    float: False,
    str: False,
    bool: False,
    list: True,
    dict: True,
    set: True,
    tuple: True
}

# Recursive travel function
def travel(items, layer: int):
    """
        DFS-like travel function to create a tree-like representation for
        N-dimensional data. It can handle the 8 data types listed in is_enumerable. 
        
        Args:
            items (any): The current layer's data
            layer (int): The layer number

        Returns:
            None
    """
    # Enumerate through the current data
    for i, item in enumerate(items):
        # Print the sticks to create the tree like structure
        print(" | "*layer, end="")
        # Print the item index and the data type
        print(f"[{i+1}] ({type(item).__name__})", end="")
        # Check if the data is iteratable
        if is_enumerable[type(item)]:
            # Prints extra line for styling if iteratable
            print()
            # Travel again for the iteratable layer
            travel(item, layer+1)
        # Not iteratable
        else:
            # Prints the single item
            print(f": {item}")
    # Returns the function
    return

# Call the travel function using the sample above
travel(samples, 0)

