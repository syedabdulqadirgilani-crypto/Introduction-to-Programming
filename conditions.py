# ==========================================
# LESSON 4: CONDITIONS
# ==========================================

# Store a person's age.
age = 20

# Check if the person is 18 or older.
if age >= 18:

    # Print this message if the condition is true.
    print("You are an adult.")

# Check if the person is younger than 18.
else:

    # Print this message if the condition is false.
    print("You are not an adult.")


# Store a student's marks.
marks = 85

# Check if marks are 90 or higher.
if marks >= 90:

    # Print the A grade.
    print("Grade A+")

# Check if marks are 80 or higher.
elif marks >= 80:

    # Print the A grade.
    print("Grade A")

# Check if marks are 70 or higher.
elif marks >= 70:

    # Print the B grade.
    print("Grade B")

# Check if marks are 60 or higher.
elif marks >= 60:

    # Print the C grade.
    print("Grade C")

# Run this if no previous condition is true.
else:

    # Print the fail message.
    print("You need to work harder.")


# Store two numbers.
number1 = 10
number2 = 20

# Check whether both numbers are equal.
if number1 == number2:

    # Print the equal message.
    print("Both numbers are equal.")

# Check whether the first number is greater.
elif number1 > number2:

    # Print the first number is greater.
    print("Number 1 is greater.")

# Run this if the second number is greater.
else:

    # Print the second number is greater.
    print("Number 2 is greater.")


# Store a username.
username = "admin"

# Store a password.
password = "12345"

# Check both conditions using AND.
if username == "admin" and password == "12345":

    # Print success message.
    print("Login successful.")

# Run this if the conditions are not both true.
else:

    # Print error message.
    print("Incorrect username or password.")


# Check a condition using OR.
has_id = True
has_ticket = False

# Check if the person has an ID or ticket.
if has_id or has_ticket:

    # Print access message.
    print("You can enter.")

# Run this if both conditions are false.
else:

    # Print rejection message.
    print("You cannot enter.")


# Check a condition using NOT.
is_raining = False

# Check if it is not raining.
if not is_raining:

    # Print the weather message.
    print("You can go outside.")
