# Import the textwrap library for the dedent function
import textwrap
# Print the title, description, and usage of the program
print(textwrap.dedent("""\
    <== PigLatin Converter ==>
    The PigLatin Converter takes an english word and converts it to pig lattin.
    Please enter a valid english, or type /exit to exit the program.
"""))

# Enter the infinite user input loop
while True:
    # Asks the user to input the english word
    original=input("> ")
    # User exits the program
    if original =="/exit":
        # Exits the infinite enter loop
        break
    # Checks if the user didn't enter a purely english word
    if not original.isalpha():
        # Prints the error message
        print("Error: Please enter a valid english word.\n")
        # Restarts the infinite user loop
        continue
    # Convert everything to lower case
    original=original.lower()
    # Set the vowel as missing before looping
    first_vowel=-1
    # Set the vowel check range
    check_range="aeiou"
    # Iterate the string
    for i, char in enumerate(original):
        # Check if it is a vowel
        if char in check_range:
            # Found the vowel and get the index
            first_vowel=i
            # Exit the find loop
            break
        # If it is not the first one
        if i==1:
            # Add y to the vowel range
            check_range+="y"
    # Vowel does not exist
    if first_vowel==-1:
        # Prints the error message
        print("Error: Please enter a valid english word.\n")
        # Restarts the infinite user loop
        continue
    # First vowel case
    elif first_vowel==0:
        # Add yay to the back
        result=original+"yay"
    # Non first vowel case
    else:
        # Make the first non vowel charactrs go to the back and add ay
        result=original[first_vowel:]+original[:first_vowel]+"ay"
    # Print the result
    print(f"The pig latin of \"{original}\" is \"{result}\".\n")
# Thanks the user when they exit the infinite input loop
print("\nThank you for using the pig latin converter!")
