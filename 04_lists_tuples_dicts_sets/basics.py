# Topic 4 - lists, tuples, dicts and sets

# LIST - ordered, can be changed, duplicates are ok
fruits = ["apple", "banana", "mango"]
fruits.append("apple")
fruits[1] = "orange"
print("list:", fruits)

# TUPLE - ordered but cannot be changed
point = (10, 20)
x, y = point            # unpacking
print("tuple:", point, "x =", x, "y =", y)

# more unpacking
first, *others = [10, 20, 30, 40]
print("first:", first, "others:", others)
a, b = 1, 2
a, b = b, a             # swap without a temp variable
print("swapped:", a, b)

# DICT - key -> value
student = {"name": "Riya", "age": 21}
student["city"] = "Surat"
print("dict:", student)
print(student.get("phone", "no phone saved"))   # get() does not crash if key is missing

for key, value in student.items():
    print(" ", key, "=", value)

# SET - no duplicates, no order
nums = {1, 2, 2, 3, 3, 3}
print("set:", nums)
a = {1, 2, 3}
b = {2, 3, 4}
print("common:", a & b, " all:", a | b, " only in a:", a - b)

# remove duplicates from a list
names = ["amit", "riya", "amit", "karan", "riya"]
print("unique names:", set(names))

print("-" * 30)

# a tuple can be a dict key because it can't change (it is hashable)
distance_km = {
    ("Surat", "Ahmedabad"): 265,
    ("Surat", "Mumbai"): 284,
}
print("Surat to Mumbai:", distance_km[("Surat", "Mumbai")], "km")

# a list can't be a key because it can change
try:
    bad = {["Surat", "Mumbai"]: 284}
except TypeError as e:
    print("Error:", e)

# mutable vs immutable
my_list = [1, 2, 3]
my_list[0] = 100        # ok
my_tuple = (1, 2, 3)
try:
    my_tuple[0] = 100   # not ok
except TypeError as e:
    print("Error:", e)

# When to use what (my notes):
# list  -> items in order, duplicates allowed (shopping list, search results)
# tuple -> fixed group of values that belong together (x, y) or (lat, long)
# dict  -> find things by a key (contact by name, user by id)
# set   -> unique items, and fast "is this inside?" checks

print("-" * 30)

# ---- cost of operations ----
# "x in my_list" checks every item one by one, so it gets slower when the list grows.
# "x in my_set" / "x in my_dict" jumps straight to the item using its hash.
import time

big_list = list(range(1_000_000))
big_set = set(big_list)

start = time.perf_counter()
for _ in range(100):
    found = 999_999 in big_list     # last item, worst case for a list
list_time = time.perf_counter() - start

start = time.perf_counter()
for _ in range(100):
    found = 999_999 in big_set
set_time = time.perf_counter() - start

print(f"100 searches in a list: {list_time:.4f} sec")
print(f"100 searches in a set:  {set_time:.6f} sec")

# other costs I learned:
# list.append(x)      fast
# list.insert(0, x)   slow for big lists, every item has to move one place
# list[i]             fast
# my_dict[key]        fast
