# In this class, we’re going to talk about strings
print('Hello, World!')  # Simple greeting

print(
    "Wow, this is much easier than Java. "
    "Would you believe this? "
    "Just messing around " + "with string concatenation." + '\nAnd a new line here.'
)

# Now we’re going to talk about some math operations
print('\n')  # blank line for readability

# Basic math
# Python has a bunch of built‑in operators
print(85 - 2 + 3 - 1)
print(56 * 98)
print(55 / 5)

# Division always returns a float
print(50 + 45 - 45 * 45 / 45)

# Exponentiation (power)
print(6 ** 2)

# Modulo – remainder after division
print(50 % 6)

# Variables and methods
# A variable is a name that stores a value
age = 34  # integer example
print(age)

# Variables are mutable, so their value can change
age = 20
name = 'Artin'
gpa = 3.6

# Casting examples:
print(int(age))     # age is already int
print(int(35.6))    # float → int (truncates, doesn’t round)

quote = "All is fair in love and war."
print(quote)

# String methods
print(quote.upper())   # ALL UPPERCASE
print(quote.title())   # Capitalize First Letter of Each Word
print(len(quote))      # Count all characters (spaces & punctuation too)

# f‑string for easy concatenation
print(f"My name is {name} and I'm {age} years old.")

# You can’t directly concatenate str + int, but f‑strings handle it.
# Augmented assignment example:
age += 56
print(age)
print(age)


# In this example, we’re demonstrating user input in Python

# Read two integers from the user and add them
x = int(input("Enter the first integer: "))
y = int(input("Enter the second integer: "))
# input() returns a string, so we convert to int for arithmetic
print("Sum of integers:", x + y)


# # Read two floats from the user and add them
# f = float(input("Enter the first decimal number: "))
# v = float(input("Enter the second decimal number: "))
# # input() returns a string, so we convert to float for arithmetic
# print("Sum of decimals:", f + v)
