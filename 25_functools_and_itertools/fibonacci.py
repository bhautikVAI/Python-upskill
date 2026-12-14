# Topic 25 - Exercise part 1: cached fibonacci with lru_cache

import functools
import time
from functools import lru_cache


def count_calls(func):
    # small decorator (topic 20) to count how many times a function runs
    @functools.wraps(func)
    def wrapper(*args):
        wrapper.calls += 1
        return func(*args)
    wrapper.calls = 0
    return wrapper


@count_calls
def fib_slow(n):
    if n < 2:
        return n
    return fib_slow(n - 1) + fib_slow(n - 2)


@lru_cache(maxsize=None)
def fib(n):
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)


start = time.perf_counter()
print("fib_slow(30) =", fib_slow(30))
print(f"  took {time.perf_counter() - start:.2f} sec, the function ran {fib_slow.calls:,} times")

start = time.perf_counter()
print("fib(30) =", fib(30))
print(f"  took {time.perf_counter() - start:.6f} sec")
print(" ", fib.cache_info())
# misses = 31 -> it really calculated fib(0) to fib(30) only once each
# hits   = 28 -> the other times the answer came from the cache

print("fib(200) =", fib(200))      # impossible without the cache, it would take years

# What lru_cache stores: a dict-like table of  arguments -> result
# fib(10) is saved as  (10) -> 55. Next time fib(10) is called, the function
# body doesn't run at all, the saved 55 is returned.

print()
print("---- When lru_cache is NOT safe ----")
print()

# 1. the data behind the function changes -> cache gives the OLD answer
prices = {"python course": 499}


@lru_cache
def get_price(item):
    return prices[item]


print("price:", get_price("python course"))
prices["python course"] = 299                  # price changed
print("price after change:", get_price("python course"), "<- still the old price!")
get_price.cache_clear()                        # have to clear the cache by hand
print("after cache_clear():", get_price("python course"))
print()


# 2. it returns a list (mutable) -> everyone shares the SAME cached list
@lru_cache
def default_skills():
    return ["python", "sql"]


skills = default_skills()
skills.append("docker")                        # I only meant to change MY list...
print("default_skills():", default_skills(), "<- the cached list changed too!")
print()


# 3. arguments must be hashable, a list can't be used as an argument
@lru_cache
def total(numbers):
    return sum(numbers)


print("total((1, 2, 3)) =", total((1, 2, 3)))  # tuple is ok
try:
    total([1, 2, 3])
except TypeError as e:
    print("total([1, 2, 3]) -> Error:", e)

# 4. also not for functions with side effects (send email, save to database, print):
#    with the cache they only really run the first time.
# 5. maxsize=None means the cache never forgets anything, memory keeps growing.
#    The default maxsize=128 keeps only the 128 most recently used results.
