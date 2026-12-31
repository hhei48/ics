# Import the input module
from input import get_score
# Import the calc module
from calc import (process_scores, calc_average)

# The main function
def main():
    """
        Main function for the program

        Args: None
        Returns: None
    """
    print("<== Welcome to the 5-mark Adjusted Average Calculator ==>\n")
    # Get the score
    scores=get_score()
    # Process the score
    processed_scores=process_scores(scores)
    # Get the average of the processed score
    average=calc_average(processed_scores)
    # Prints the average
    print(f"\nThe adjusted average is {average:g}.")

# Runs if it is main
if __name__=="__main__":
    # Runs the main function
    main()
