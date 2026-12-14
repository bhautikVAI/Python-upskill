# Topic 7 - Scope
# LEGB rule: Python looks for a name in this order
#   L - Local      (inside the current function)
#   E - Enclosing  (inside the outer function, if there is one)
#   G - Global     (top level of the file)
#   B - Built-in   (print, len, list ...)
#
# For each snippet: guess the output first, then press Enter.


# ---------------- Snippet 1 ----------------
print("Snippet 1: changing a global variable inside a function")
input("(guess first, then press Enter)")

score = 10


def add_bonus():
    score = score + 5    # looks ok?
    return score


try:
    add_bonus()
except UnboundLocalError as e:
    print("Error:", e)

# Why: because "score = ..." is inside the function, Python decides that
# score is a LOCAL variable for the whole function. So on the right side
# it reads the local score, which has no value yet -> error.
# It does NOT fall back to the global one.
# Fix: pass the value in and return the new value (better than using "global")


def add_bonus_fixed(current_score):
    return current_score + 5


score = add_bonus_fixed(score)
print("score is now", score)


# ---------------- Snippet 2 ----------------
print()
print("Snippet 2: functions created inside a loop")
input("(guess first, then press Enter)")


def make_multipliers():
    funcs = []
    for n in range(1, 4):
        funcs.append(lambda x: x * n)
    return funcs


for f in make_multipliers():
    print(f(10))    # I expected 10, 20, 30

# It prints 30, 30, 30
# Why: the lambda does not save the value of n when it is made.
# It looks up n in the ENCLOSING function only when it is called.
# By then the loop is finished and n is 3.
# Fix: default values are saved when the function is made, so use n=n


def make_multipliers_fixed():
    funcs = []
    for n in range(1, 4):
        funcs.append(lambda x, n=n: x * n)
    return funcs


print("fixed:", [f(10) for f in make_multipliers_fixed()])


# ---------------- Snippet 3 ----------------
print()
print("Snippet 3: using a built-in name as my variable")
input("(guess first, then press Enter)")

list = ["a", "b", "c"]     # oops, I named my variable "list"

try:
    letters = list("xyz")
    print(letters)
except TypeError as e:
    print("Error:", e)

# Why: my global "list" is found before the built-in list (G comes before B),
# so list("xyz") tries to call my list object.
# Fix: never use names like list, dict, str, id, sum as variable names.
del list                   # remove my variable, now the built-in works again
print(list("xyz"))


# ---------------- global and nonlocal ----------------
print()
counter = 0


def increase():
    global counter    # works, but any function can change counter now
    counter += 1


increase()
increase()
print("global counter:", counter)


def make_counter():
    count = 0

    def increase():
        nonlocal count     # use count from the enclosing function
        count += 1
        return count

    return increase


click = make_counter()
click()
click()
print("nonlocal counter:", click())

# Why globals cause bugs: any function can change them, so when the value
# is wrong it is hard to find WHO changed it. Passing values in and returning
# them is easier to follow and to test.
