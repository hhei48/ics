# The calc module holds all functions regarding mathematical calculation

def process_scores(scores):
    """
        Finds the lowest score in the score list and removes it from the array

        Args:
            scores (list): The user's score array

        Returns
            list: The processed score array
    """
    # Set the lowest score as the first
    lowest_score=scores[0]
    # Set the lowest score index as the first
    lowest_score_index=0
    # Loop through the score array
    for i, current_score in enumerate(scores):
        # Check if the current score is lower than the lowest score
        if current_score<lowest_score:
            # Change up the lowest score
            lowest_score=current_score
            # Change the lowest score index
            lowest_score_index=i
    # Remove the lowest score
    scores[lowest_score_index]=0
    # Returns the lowest score
    return scores

def calc_average(items):
    """
        Calculates the average of the array

        Args:
            items (list): The array

        Returns:
            float: The average of the array
    """
    # Declare the sum as 0 first
    sum=0
    # Loop through the array
    for item in items:
        # Add up to the sum
        sum+=item
    # Returns the average of the array, -1 length 
    return sum/(len(items)-1)

# Runs only if it is main
if __name__=="__main__":
    # The array for testing the functions
    test_scores=[10, 9, 6, 7, 8]
    # Testing the process_scores function
    processed_scores=process_scores(test_scores)
    # Prints the function
    print(f"[TEST] Processed score = {processed_scores}")
    # Tests the calc_average function
    average=calc_average(processed_scores)
    # Prints the average
    print(f"[TEST] Average = {average}")
