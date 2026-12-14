# Topic 11 - Functions in depth


# ---- *args and **kwargs ----
def describe(*args, **kwargs):
    print("args (tuple):", args)
    print("kwargs (dict):", kwargs)
    for i, value in enumerate(args):
        print(f"  arg {i}: {value}")
    for key, value in kwargs.items():
        print(f"  {key} = {value}")


describe(1, "hello", [1, 2], name="Riya", age=21)
print()

# * and ** also work the other way, to unpack when calling
numbers = [10, 20, 30]
info = {"city": "Surat", "pin": 395007}
describe(*numbers, **info)

print("-" * 40)


# ---- the mutable default bug ----
def add_item(item, items=[]):
    items.append(item)
    return items


print(add_item("apple"))     # ['apple']
print(add_item("banana"))    # I expected ['banana'] but got ['apple', 'banana']

# Why: the default list is created only ONCE, when "def" runs.
# Every call that uses the default shares that same list.


def add_item_fixed(item, items=None):
    if items is None:
        items = []          # new list every call
    items.append(item)
    return items


print(add_item_fixed("apple"))
print(add_item_fixed("banana"))

print("-" * 40)


# ---- keyword-only arguments (everything after * must be named) ----
def create_user(name, *, age, city="Ahmedabad"):
    return f"{name}, {age} years, {city}"


print(create_user("Amit", age=25))
print(create_user("Neha", age=22, city="Vadodara"))

try:
    create_user("Karan", 30)        # age is not named -> error
except TypeError as e:
    print("Error:", e)

print("-" * 40)


# ---- functions are values too ----
def shout(text):
    return text.upper() + "!"


def whisper(text):
    return text.lower() + "..."


def greet(style_function):
    # I pass a function in and call it here
    print(style_function("Hello there"))


greet(shout)
greet(whisper)

# functions inside a dict
operations = {
    "add": lambda a, b: a + b,
    "sub": lambda a, b: a - b,
    "mul": lambda a, b: a * b,
}
for name, func in operations.items():
    print(name, "10 and 5 =", func(10, 5))

# lambda is a small function without a name, mostly used inline like this
words = ["banana", "kiwi", "apple", "mango"]
print(sorted(words, key=lambda w: len(w)))
