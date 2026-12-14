# Topic 13 - References and copying

import copy

# ---- names point to objects ----
a = [1, 2, 3]
b = a              # b is NOT a copy, it's another name for the same list
b.append(4)
print("a:", a)     # a changed too
print("a is b:", a is b)

c = [1, 2, 3, 4]
print("a == c:", a == c)   # same values -> True
print("a is c:", a is c)   # different objects -> False

# immutable things (int, str, tuple) can't change,
# so "changing" them creates a new object
x = 10
y = x
y += 1
print("x:", x, "y:", y)

print("-" * 40)

# ---- the bug: copying a nested list ----
# each inner list is [student, marks]
class_a = [["Riya", 88], ["Amit", 92]]

class_b = class_a.copy()     # shallow copy (same as class_a[:] or list(class_a))
class_b.append(["Karan", 75])
class_b[0][1] = 50           # change Riya's marks only in class_b... I thought

print("class_a:", class_a)   # Riya has 50 in class_a too!
print("class_b:", class_b)

# Why: copy() makes a new OUTER list (that's why Karan is only in class_b)
# but the inner lists are still the same objects in both
print("same inner list?", class_a[0] is class_b[0])

print("-" * 40)

# ---- the fix: deepcopy copies the inner lists too ----
class_a = [["Riya", 88], ["Amit", 92]]
class_b = copy.deepcopy(class_a)
class_b[0][1] = 50

print("class_a:", class_a)   # not changed
print("class_b:", class_b)
print("same inner list?", class_a[0] is class_b[0])

# So:
# b = a              -> same object, no copy at all
# a.copy()           -> new outer list, inner items shared (fine for a flat list)
# copy.deepcopy(a)   -> everything copied (needed for nested lists/dicts)
