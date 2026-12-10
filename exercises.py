# Exercise 1: Create a function that prints your name.
def my_name():

    # Print your name.
    print("My name is Alan")

# Call the function.
my_name()


# Exercise 2: Create a function that multiplies two numbers.
def multiply(a, b):

    # Multiply both numbers.
    return a * b

# Call the function.
answer = multiply(5, 4)

# Print the result.
print("Multiplication:", answer)


# Exercise 3: Create a function that calculates age.
def calculate_age(birth_year):

    # Subtract birth year from 2026.
    age = 2026 - birth_year

    # Return the calculated age.
    return age

# Calculate age using a birth year.
my_age = calculate_age(2005)

# Print the age.
print("Your age:", my_age)
