# Lesson 05: Lists, Tuples, and Dictionaries
# ============================================


# ── LISTS ──────────────────────────────────────────────────────────────────
# Lists are ordered, mutable collections.

colors = ["red", "green", "blue"]
print(colors)

# Indexing (0-based) and slicing
print(colors[0])        # red
print(colors[-1])       # blue  (last element)
print(colors[0:2])      # ['red', 'green']

# Modifying a list
colors.append("yellow")        # add to end
colors.insert(1, "orange")     # insert at index 1
colors.remove("green")         # remove by value
popped = colors.pop()          # remove and return last item
print(colors)
print("Popped:", popped)

# Useful list operations
numbers = [3, 1, 4, 1, 5, 9, 2, 6]
print(len(numbers))             # length
print(sorted(numbers))          # sorted copy
print(sum(numbers))             # sum
numbers.sort()                  # sort in place
print(numbers)

# List comprehension – concise way to build a new list
squares = [x ** 2 for x in range(1, 6)]
print(squares)   # [1, 4, 9, 16, 25]

evens = [x for x in range(20) if x % 2 == 0]
print(evens)


# ── TUPLES ─────────────────────────────────────────────────────────────────
# Tuples are ordered, *immutable* collections.

point = (3, 7)
rgb = (255, 128, 0)

x, y = point                # tuple unpacking
print(f"x={x}, y={y}")

print(rgb[0])               # 255
print(len(rgb))             # 3


# ── DICTIONARIES ───────────────────────────────────────────────────────────
# Dictionaries store key→value pairs (unordered until Python 3.7+, now ordered).

person = {
    "name": "Alice",
    "age": 30,
    "city": "Berlin",
}

# Accessing values
print(person["name"])
print(person.get("country", "Unknown"))  # safe access with default

# Modifying
person["age"] = 31
person["email"] = "alice@example.com"
del person["city"]
print(person)

# Iterating
for key, value in person.items():
    print(f"  {key}: {value}")

# Dictionary comprehension
word_lengths = {word: len(word) for word in ["apple", "banana", "cherry"]}
print(word_lengths)

# Checking membership
print("name" in person)        # True
print("phone" in person)       # False


# ── SETS ───────────────────────────────────────────────────────────────────
# Sets store unique, unordered values.

a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

print(a | b)   # union:        {1, 2, 3, 4, 5, 6}
print(a & b)   # intersection: {3, 4}
print(a - b)   # difference:   {1, 2}

unique_chars = set("mississippi")
print(unique_chars)   # {'m', 'i', 's', 'p'} (order may vary)
