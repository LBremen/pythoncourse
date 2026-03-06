# Lesson 01: Hello World and Basic Output
# =========================================
# This is the traditional first program in any language.
# In Python, printing to the screen is done with the print() function.

print("Hello, World!")

# You can print multiple items by separating them with commas.
print("Hello", "Python", "learner!")

# print() adds a newline at the end by default.
# You can change this with the 'end' parameter.
print("No newline here", end=" ")
print("-- same line!")

# Printing numbers works the same way.
print(42)
print(3.14)

# You can combine text and numbers using f-strings (formatted string literals).
name = "Alice"
age = 30
print(f"My name is {name} and I am {age} years old.")

# Comments (like these lines starting with #) are ignored by Python.
# They are notes for humans reading the code.
