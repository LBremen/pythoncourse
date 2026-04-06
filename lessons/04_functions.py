# Lesson 04: Functions
# ======================
# Functions let you package reusable blocks of code.
# Define a function with 'def', followed by the name and parameters.


def greet(name):
    """Return a greeting string for the given name."""
    return f"Hello, {name}!"


print(greet("Alice"))
print(greet("Bob"))


# --- Default parameter values ---
def power(base, exponent=2):
    """Return base raised to exponent (default: squared)."""
    return base ** exponent


print(power(3))       # 9  (uses default exponent=2)
print(power(2, 10))   # 1024


# --- Multiple return values (returned as a tuple) ---
def min_max(numbers):
    """Return the minimum and maximum of a list."""
    return min(numbers), max(numbers)


low, high = min_max([4, 1, 9, 2, 7])
print(f"min={low}, max={high}")


# --- Keyword arguments ---
def describe_person(name, age, city="Unknown"):
    print(f"{name} is {age} years old and lives in {city}.")


describe_person("Carol", 28, city="Paris")
describe_person(age=35, name="Dave")


# --- Variable number of arguments (*args) ---
def add_all(*numbers):
    """Sum any number of arguments."""
    return sum(numbers)


print(add_all(1, 2, 3, 4, 5))   # 15


# --- Keyword arguments dict (**kwargs) ---
def print_info(**details):
    for key, value in details.items():
        print(f"  {key}: {value}")


print_info(language="Python", version=3, open_source=True)


# --- Lambda (anonymous) functions ---
square = lambda x: x * x
print(square(7))   # 49

# Lambdas are often used with built-in functions like sorted() and map().
words = ["banana", "apple", "cherry", "date"]
print(sorted(words, key=lambda w: len(w)))
