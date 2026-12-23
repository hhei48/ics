# Import the word list 
from word_list import words as dictionary
# Import dedent function to make code nicer
from textwrap import dedent
# Import term color for terminal colors
from termcolor import colored
# Improt regex for clean word search
from re import match

# Main infinite menu loop
while True:
    # Choices checking loop
    while True:
        # Prints the menu of options
        print(dedent("""
            <== Menu of Options for our Dictionary ==>
            1) See number of words 
            2) Count number of words starting with a letter
            3) See the longest word                  
            4) Search for a word
            5) Exit
        """))
        # Error handling for the user choice input
        try:
            # Attempt to get an integer choice
            choice=int(input("Please enter your choice: "))
        # Not an integer choice because you cannot cast it
        except ValueError:
            # Prints the error message
            print(colored("Error: Please enter a valid choice", "red"))
            # Restarts the error loop
            continue
        # Checks if the choice is valid
        if 1<=choice<=5:
            # Exits the loop if it is valid
            break
        # Invalid choice
        else:
            # Prints the error message with red color
            print(colored("Error: Please enter a valid choice", "red"))
    
    # Print an extra line for styling
    print()

    # Running the menu of choice
    match choice:
        # First choice
        case 1:
            # Prints the number of words in the dictionary
            print(f"There are {len(dictionary)} words in the dictionary.")  
        # Second choice
        case 2:
            # Enter the checking loop
            while True:
                # Gets a letter 
                letter=input("Please enter a letter: ")
                # Check if it is not one character long
                if len(letter)!=1:
                    # Prints the error message in red
                    print(colored("Error: Please enter a letter.\n", "red"))
                    # Restarts the loop
                    continue
                # Check if it is not an alphabet
                if not letter.isalpha():
                    # Prints the error message
                    print(colored("Error: Please enter a valid alphabet.\n", "red"))
                # It is an alphabet
                else:
                    # Exits the checking loop
                    break
            # Init the counting varliable
            count=0
            # Convert to lower case just in case the user entered upper case
            letter=letter.lower()
            # Iterate through each word in the dictionaryt
            for word in dictionary:
                # Check if the first character is the samea s the letter
                if word[0]==letter:
                    # Add one to the counter if it is
                    count+=1
            # Prints the number of words matching the user's letter
            print(f"There are {count} words starting with {letter}.")
        # Third option
        case 3:
            # Set as empty as the min
            max_word=""
            # Iterate through the dictionary
            for index, word in enumerate(dictionary):
                # See if the current word is longer than our stored max
                if len(word)>len(max_word):
                    # Replace if it is 
                    max_word=word
            # Prints the longest word
            print(f"The longest word is {max_word}.")
        # 4th option
        case 4:
            # Enter the input checking loop
            while True:
                # 
                search=input("Please enter a word: ")
                # Regex check if it is actually a word may contains a dash
                if match("^[\w-]+$", search):
                    # Breaks if it is a word
                    break
                # Not a word
                else:
                    # Tells the user it is not a word in red
                    print(colored("Error: Please enter a valid word.\n", "red"))
            # Checks if the word is in the dictionary
            if search.lower() in dictionary:
                # Tell the user it is in green
                print(colored(f"{search} is in the dictionary.", "green"))
            # Not 
            else:
                # Tell the user it is not in the dictionary in red
                print(colored(f"{search} is not in the dictionary.", "red"))
        # 5th option
        case 5:
            # Exits the forever loop
            break
