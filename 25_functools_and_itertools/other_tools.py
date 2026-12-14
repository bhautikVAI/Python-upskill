# Topic 25 - partial, reduce, chain, islice

from functools import partial, reduce
from itertools import chain, islice


# ---- partial: a new function with some arguments already filled in ----
def power(base, exponent):
    return base ** exponent


square = partial(power, exponent=2)
cube = partial(power, exponent=3)
print("square(5) =", square(5), "| cube(2) =", cube(2))

from_binary = partial(int, base=2)       # works with built-in functions too
print("from_binary('1010') =", from_binary("1010"))

print("-" * 40)

# ---- reduce: combine a list into ONE value, two items at a time ----
numbers = [2, 3, 4, 5]
product = reduce(lambda a, b: a * b, numbers)       # ((2 * 3) * 4) * 5
print("product of", numbers, "=", product)

longest = reduce(lambda a, b: a if len(a) >= len(b) else b, ["api", "python", "sql"])
print("longest word:", longest)
# for sum, max and min I still use sum(), max(), min(), they are easier to read

print("-" * 40)

# ---- chain: loop over many lists as if they were one ----
backend = ["python", "fastapi", "mongodb"]
frontend = ["react", "css"]
devops = ["docker"]

print("all skills:", end=" ")
for skill in chain(backend, frontend, devops):
    print(skill, end=" ")
print()
# same as backend + frontend + devops, but it doesn't build a new list

print("-" * 40)


# ---- islice: slicing for generators ----
def count_up(start):
    # this generator never ends
    n = start
    while True:
        yield n
        n += 1


print("first 5:", list(islice(count_up(1), 5)))
print("skip 10, then take 5:", list(islice(count_up(1), 10, 15)))

squares = (n * n for n in range(100))
try:
    squares[:5]                  # generators can't be sliced like lists
except TypeError as e:
    print("Error:", e)
print("first 5 squares:", list(islice(squares, 5)))
