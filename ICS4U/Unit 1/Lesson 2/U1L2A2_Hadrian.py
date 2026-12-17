# Import the regex library
import re

# Function for validating the password
def is_valid(password):
    # Regex pattern
    regex=(
        # Contains upper case
        r"(?=.*[A-Z])"
        # Contains lower case
        r"(?=.*[a-z])"
        # Contains special charactera
        r"(?=.*[^\w\s])"
        # Contains decimal numbers
        r"(?=.*\d)"
        # Has to be at the back because it consumes the rest of the string
        r"\S{8,}"
    )
    # Regex match
    match=re.fullmatch(regex, password)
    # Return as boolean
    return bool(match)

# Print the title
print("<== Password Checker ==>")
# User inputs the password
password=input("Please enter a password: ")

# Prints an extra line for styling
print()
# Check if the password is valid
if is_valid(password):
    # Tells the user the password is valid
    print("Your password is secure.")
# Password is invalid
else:
    # tells the user to change the password because it is not secure
    print("Your password is insecure, please change it immediately.")
