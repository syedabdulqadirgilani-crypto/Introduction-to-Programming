# ==========================================
# LESSON 5: INTRODUCTION TO LISTS
# ==========================================

# Create a list of student names.
students = ["AO", "A", "S", "U"]

# Print the complete list.
print(students)

# Print the first student.
print(students[0])

# Print the second student.
print(students[1])

# Print the last student.
print(students[-1])

# Add a new student to the list.
students.append("Ay")

# Print the updated list.
print(students)

# Remove a student from the list.
students.remove("A")

# Print the list after removing a student.
print(students)

# Count the number of students.
print(len(students))

# Sort the student names alphabetically.
students.sort()

# Print the sorted list.
print(students)

# Reverse the list.
students.reverse()

# Print the reversed list.
print(students)


# Create a list of numbers.
numbers = [10, 20, 30, 40, 50]

# Print the first three numbers.
print(numbers[0:3])

# Print the sum of all numbers.
print(sum(numbers))

# Print the smallest number.
print(min(numbers))

# Print the largest number.
print(max(numbers))


# Create a list of marks.
marks = [80, 90, 75, 85]

# Calculate the total marks.
total = sum(marks)

# Calculate the number of subjects.
subjects = len(marks)

# Calculate the average marks.
average = total / subjects

# Print the average.
print("Average marks:", average)


# Create a list of fruits.
fruits = ["Apple", "Banana", "Mango"]

# Use a loop to print every fruit.
for fruit in fruits:

    # Print the current fruit.
    print(fruit)


# Create a list of numbers.
numbers = [1, 2, 3, 4, 5]

# Loop through every number.
for number in numbers:

    # Multiply each number by 2.
    result = number * 2

    # Print the result.
    print(result)
