# ==========================================
# LESSON 2: FUNCTIONS
# ==========================================

# Create a function called greet.
def greet():

    # Print a welcome message.
    print("Hello! Welcome to Python.")

# Call the greet function.
greet()


# Create a function with a name parameter.
def greet_person(name):

    # Print a personalized message.
    print("Hello", name)

# Call the function with Ali.
greet_person("Ali")

# Call the function with Ahmed.
greet_person("Ahmed")


# Create a function that adds two numbers.
def add_numbers(a, b):

    # Calculate the sum of both numbers.
    result = a + b

    # Return the answer.
    return result

# Call the function and store its answer.
answer = add_numbers(10, 20)

# Print the answer.
print("Addition:", answer)


# Create a function that calculates a square.
def square(number):

    # Multiply the number by itself.
    return number * number

# Calculate the square of 5.
result = square(5)

# Print the result.
print("Square:", result)


# Create a function that calculates the average.
def calculate_average(a, b, c):

    # Add all three numbers.
    total = a + b + c

    # Divide the total by three.
    average = total / 3

    # Return the average.
    return average

# Calculate the average of three numbers.
average_result = calculate_average(10, 20, 30)

# Print the average.
print("Average:", average_result)
