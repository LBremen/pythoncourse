# Lesson 02: Variables and Data Types
# =====================================
# Variables store values. You create them by assigning a value with '='.

# --- Integers (whole numbers) ---
count = 10
year = 2024
negative = -5
print(count, year, negative)

# --- Floats (decimal numbers) ---
price = 9.99
pi = 3.14159
print(price, pi)

# --- Strings (text) ---
greeting = "Hello"
name = 'World'           # single or double quotes both work
multiline = """This
spans multiple
lines."""
print(greeting, name)
print(multiline)

# --- Booleans (True / False) ---
is_sunny = True
is_raining = False
print(is_sunny, is_raining)

# --- NoneType (absence of a value) ---
nothing = None
print(nothing)

# --- Checking the type of a variable ---
print(type(count))      # <class 'int'>
print(type(price))      # <class 'float'>
print(type(greeting))   # <class 'str'>
print(type(is_sunny))   # <class 'bool'>
print(type(nothing))    # <class 'NoneType'>

# --- Type conversion ---
x = int("42")           # string -> int
y = float("3.14")       # string -> float
z = str(100)            # int -> string
print(x, y, z)

# --- Basic arithmetic ---
a = 10
b = 3
print(a + b)    # addition:       13
print(a - b)    # subtraction:     7
print(a * b)    # multiplication: 30
print(a / b)    # division:        3.333...
print(a // b)   # floor division:  3
print(a % b)    # modulus:         1
print(a ** b)   # exponentiation: 1000
