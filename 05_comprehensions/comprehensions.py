# Topic 5 - Comprehensions
# I wrote each one as a normal loop first, then as a comprehension

numbers = [4, 11, 8, 15, 2, 23, 42, 7]
names = ["amit", "riya", "karan", "neha"]

# 1. squares
squares = []
for n in range(1, 6):
    squares.append(n * n)
print("1 loop:", squares)

squares = [n * n for n in range(1, 6)]
print("1 comp:", squares)

# 2. only even numbers (condition)
evens = []
for n in numbers:
    if n % 2 == 0:
        evens.append(n)
print("2 loop:", evens)

evens = [n for n in numbers if n % 2 == 0]
print("2 comp:", evens)

# 3. names with capital first letter
capital = []
for name in names:
    capital.append(name.title())
print("3 loop:", capital)

capital = [name.title() for name in names]
print("3 comp:", capital)

# 4. dict comprehension: name -> length of name
name_length = {}
for name in names:
    name_length[name] = len(name)
print("4 loop:", name_length)

name_length = {name: len(name) for name in names}
print("4 comp:", name_length)

# 5. set comprehension: unique last digits
last_digits = set()
for n in numbers:
    last_digits.add(n % 10)
print("5 loop:", last_digits)

last_digits = {n % 10 for n in numbers}
print("5 comp:", last_digits)

print("-" * 40)

# The one where the loop is better.
# Giving grades with many conditions. The comprehension works,
# but it's one long line and hard to read:
marks = [35, 78, 92, 50, 64, 18, 88]

grades = ["A" if m >= 85 else "B" if m >= 70 else "C" if m >= 50 else "Fail" for m in marks]
print("comp:", grades)

# so I kept the loop version for this one
grades = []
for m in marks:
    if m >= 85:
        grades.append("A")
    elif m >= 70:
        grades.append("B")
    elif m >= 50:
        grades.append("C")
    else:
        grades.append("Fail")
print("loop:", grades)

# My rule: if it fits in one line and reads like a sentence -> comprehension.
# If it has many if/else or I need print() / try inside -> normal loop.
