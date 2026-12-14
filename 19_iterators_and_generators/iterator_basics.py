# Topic 19 - Iterators and generators (basics)

import sys

# ---- the iterator protocol ----
# iter() gives an iterator, next() gives the next item
nums = [10, 20, 30]
it = iter(nums)
print(next(it))
print(next(it))
print(next(it))
try:
    next(it)
except StopIteration:
    print("StopIteration -> no more items")

# a for loop does exactly this for me: iter() once, then next() until StopIteration
print()


# ---- my own iterator class ----
class Countdown:
    def __init__(self, start):
        self.current = start

    def __iter__(self):
        return self

    def __next__(self):
        if self.current <= 0:
            raise StopIteration
        value = self.current
        self.current -= 1
        return value


print("Class:    ", list(Countdown(5)))


# ---- same thing with a generator, much shorter ----
def countdown(start):
    while start > 0:
        yield start        # pause here and give back a value
        start -= 1


print("Generator:", list(countdown(5)))
print()


# ---- generators are lazy: code runs only when the next value is asked ----
def numbers():
    print("  (start)")
    yield 1
    print("  (after 1)")
    yield 2
    print("  (end)")


gen = numbers()
print("Generator made, nothing printed yet")
print("got", next(gen))
print("got", next(gen))
print()

# ---- list comprehension vs generator expression ----
squares_list = [n * n for n in range(1_000_000)]   # builds all 1 million now
squares_gen = (n * n for n in range(1_000_000))    # builds nothing yet

print("list size:     ", sys.getsizeof(squares_list), "bytes")
print("generator size:", sys.getsizeof(squares_gen), "bytes")
print("same sum?", sum(squares_list) == sum(squares_gen))

# note: a generator can be used only ONE time
print("sum again:", sum(squares_gen))   # 0, it is already used up
