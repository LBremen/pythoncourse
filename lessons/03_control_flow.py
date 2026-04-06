# Lesson 03: Control Flow – if / elif / else and Loops
# =======================================================

# --- if / elif / else ---
temperature = 25

if temperature > 30:
    print("It's hot outside.")
elif temperature > 20:
    print("It's warm outside.")
elif temperature > 10:
    print("It's cool outside.")
else:
    print("It's cold outside.")

# Comparison operators: ==  !=  <  >  <=  >=
# Logical operators:    and  or  not

score = 85
if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
else:
    grade = "F"
print(f"Score {score} -> Grade {grade}")

# --- while loop ---
# Repeats as long as the condition is True.
countdown = 5
while countdown > 0:
    print(f"T-minus {countdown}")
    countdown -= 1
print("Liftoff!")

# --- for loop ---
# Iterates over a sequence (list, range, string, …).
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(f"I like {fruit}")

# range(start, stop, step) generates a sequence of numbers.
for i in range(1, 6):
    print(i, end=" ")
print()  # newline after the row

# --- break and continue ---
for number in range(1, 11):
    if number == 5:
        continue        # skip 5
    if number == 8:
        break           # stop at 8
    print(number, end=" ")
print()

# --- Nested loops ---
for row in range(1, 4):
    for col in range(1, 4):
        print(f"({row},{col})", end=" ")
    print()
