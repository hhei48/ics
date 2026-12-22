# Vowel set
VOWELS={'a', 'e', 'i', 'o', 'u'}

# Ask the user to input the sentence
user_input=input("Please enter a sentence: ")
# Convert the input to all lower case
user_input=user_input.lower()

# Extract the vowels in the user input sentence
parsed=[i for i in user_input if i in VOWELS]
# Print the number of vowels
print(f"There are {len(parsed)} vowels in your sentence.")
