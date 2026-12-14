# Topic 20 - Decorators

import time


# ---- functions are objects ----
def say_hello(name):
    return f"Hello {name}"


greet = say_hello        # no brackets: not calling it, just another name for the same function
print(greet("Riya"))
print(say_hello)         # <function say_hello at 0x...>


def run_twice(func, value):     # a function can be passed in like any value
    print(func(value))
    print(func(value))


run_twice(say_hello, "Amit")

print("-" * 40)


# ---- a decorator by hand (without @) ----
# A decorator is a function that takes a function and returns a NEW function
# that usually calls the old one and does something extra.
def shout(func):
    def wrapper(name):
        result = func(name)
        return result.upper() + "!"
    return wrapper


loud_hello = shout(say_hello)
print(loud_hello("Neha"))


# ---- the same thing with @ ----
# writing @shout above the function is just a short way of writing:
#   welcome = shout(welcome)
@shout
def welcome(name):
    return f"Welcome to the team, {name}"


print(welcome("Karan"))

print("-" * 40)


# ---- Exercise: @timed ----
def timed(func):
    def wrapper(*args, **kwargs):           # *args, **kwargs so it works with any function
        start = time.perf_counter()
        result = func(*args, **kwargs)      # call the real function
        seconds = time.perf_counter() - start
        print(f"[timed] {func.__name__} took {seconds:.4f} sec")
        return result                       # give back what the real function returned
    return wrapper


@timed
def slow_sum(n):
    total = 0
    for i in range(n):
        total += i
    return total


@timed
def download_report(name, wait=0.5):
    time.sleep(wait)     # pretend this is a slow download
    return f"{name}.pdf downloaded"


print(slow_sum(1_000_000))
print(download_report("sales"))
print(download_report("users", wait=0.2))

# Easy mistake: forgetting "return result" in wrapper.
# Then the time still prints, but slow_sum() returns None.
