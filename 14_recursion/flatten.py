# Topic 14 - Recursion
# A recursive function calls itself.
# It needs a BASE CASE (when to stop) and a RECURSIVE CASE (call itself with a smaller problem)

import sys


def countdown(n):
    if n == 0:              # base case
        print("Go!")
        return
    print(n)
    countdown(n - 1)        # recursive case


countdown(3)
print()


# flatten a nested list of any depth
def flatten(items):
    result = []
    for item in items:
        if isinstance(item, list):
            result.extend(flatten(item))    # it's a list -> flatten it too
        else:
            result.append(item)             # base case: a normal value
    return result


nested = [1, [2, 3], [4, [5, [6, 7]]], 8, []]
print("nested:   ", nested)
print("recursive:", flatten(nested))


# same thing with a loop and a stack (no recursion)
def flatten_loop(items):
    result = []
    stack = list(reversed(items))
    while stack:
        item = stack.pop()
        if isinstance(item, list):
            stack.extend(reversed(item))    # reversed so the order stays the same
        else:
            result.append(item)
    return result


print("loop:     ", flatten_loop(nested))

# Which is clearer? For me the recursive one, because the data itself is nested,
# so the code looks like the data. The loop version needs the stack trick.
# But a loop is better when the depth can be very large (see below).

print()

# recursion limit
print("Recursion limit:", sys.getrecursionlimit())


def no_base_case(n):
    return no_base_case(n + 1)     # never stops


try:
    no_base_case(1)
except RecursionError as e:
    print("RecursionError:", e)
