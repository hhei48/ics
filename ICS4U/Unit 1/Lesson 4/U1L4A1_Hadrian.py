# Create a main function
def main():
    # Enter the number infinite loop
    while True:
        # Enter the input infinite loop
        while True:
            # Error handling
            try:
                # Ask the user to input an integer
                num=int(input("Please enter an integer: "))
            # The number is not an integer 
            except ValueError:
                # Prints the error message
                print("Error: Please enter an integer.\n")
                # Goes back to the front
                continue
            # The number is not positiive
            if num<=0:
                # Prints the error messaghe
                print("Error: please enter a valid number.\n")
                # Goes back to the front
                continue
            # Passes everything
            else:
                # Breaks out of the infinite error loop
                break

        # Loop through like the assignment requirement
        for i in range(num, 0, -3):
            # Divisible by 9
            if i%9==0:
                # Skip
                continue
            # Print the number
            print(i)
            # Prints a number divisible by 17
            if i%17==0:
                # Prints the bye message
                print("Done!")
                # Exits the program
                return
        # Prints an extra line for styling
        print()

# Calls the main function
main()
