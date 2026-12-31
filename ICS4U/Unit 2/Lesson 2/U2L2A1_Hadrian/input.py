# The input module holds all functions regarding input

def array_string_to_int(items):
    """
        Converts a string array to an integer array with error checking

        Args:
            items (list): The string array

        Returns:
            list: The integer version of the array
    """
    # Error checking
    try:
        # Returns the integer version of the string array
        return [int(item) for item in items]
    # Not an integer
    except ValueError:
        # Return as invalid
        return False

def validate(items):
    """
        Validates the array score

        Args:
            items (list): The score array

        Returns:
            bool: If it is valid or not
    """
    # Loop through each item
    for item in items:
        # Check if is it invalid
        if not 0<=item<=100:
            # Returns invalid
            return False
    # Returns as valid
    return True
        

def get_score():
    """
        Gets the 5 mark score array from the user, with validations.

        Args: None

        Returns:
            list: a valid 5 mark score array
    """
    # Enter the error loop
    while True:
        # Tells the user to input 5 scores
        print("Please enter 5 score")
        # Takes the input as a string
        scores_string=input("> ")
        # Convert the string to an array
        scores_string_array=scores_string.split()
        # Check if the score array has only 5 scores
        if len(scores_string_array)!=5:
            # Tell the user it is invalid
            print("Error: Please enter 5 scores\n")
            # Restarts the loop
            continue
        # Declares the score array for adding
        scores=array_string_to_int(scores_string_array)
        # Checks if the score array are integers only
        if not scores:
            # Tell the user to input an integer
            print("Error: Please enter an integer\n")
            # Goes back
            continue
        # Checks if the scores are valid
        if not validate(scores):
            # Tells the user the score is invalid
            print("Error: Please enter a valid score\n")
            # Goes back
            continue
        # Returns the parsed score array
        return scores

# Only runs if it is main
if __name__=="__main__":
    # Tests the get score 
    scores=get_score()
    # Prints the score
    print(f"[TEST] Scores = {scores}")
