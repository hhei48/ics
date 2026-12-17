# Import the datetime library
from datetime import date, datetime
# Tell user what to input
print("Enter your birthday in dd/mm/yyyy (Ex. 20/02/1991)")
# Inifinte loop for checking error
while True:
    # Asks the user to input the date
    birthday_raw=input("> ")
    # Try
    try:
        # Parse the time to a correct date
        birthday=datetime.strptime(birthday_raw, "%d/%m/%Y").date()
    # Date is invalid
    except ValueError:
        # tell the user the date is invalid
        print("Error: The date is invalid.\n")
        # Restarts the error loop
        continue
    # Exits if there are no errors
    break

# Extra line for styling
print()

# Get current year
current_year=date.today().year
# Loop for the next five year (including this year)
for year in range(current_year, current_year+5):
    # Replace the original birthday with the current year iteration
    new_birthday=birthday.replace(year=year)
    # Get the day of the week for that date
    weekday=new_birthday.strftime("%A")
    # Tells the user the day of the week
    print(f"In {year} your birthday will be on {weekday}.")
