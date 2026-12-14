# Topic 2 - Strings and numbers (small things I tried first)

# ---- numbers ----
print(7 / 2)     # 3.5  normal division always gives float
print(7 // 2)    # 3    floor division
print(7 % 2)     # 1    remainder
print(2 ** 10)   # 1024
print(int("42") + 8)
print(float("3.5") * 2)

# the strange one
print(0.1 + 0.2)          # 0.30000000000000004
print(0.1 + 0.2 == 0.3)   # False !!
print(round(2.675, 2))    # 2.67 not 2.68, again because of float
# floats are stored in binary so 0.1 is not exactly 0.1
# for money I should use Decimal (see receipt.py)

print("-" * 30)

# ---- strings ----
name = "  python learning  "
print(name.strip())
print(name.strip().title())
print(name.upper())
print(name.replace("learning", "practice"))
print("learning" in name)
print("a,b,c".split(","))
print("-".join(["2026", "12", "02"]))

# slicing [start:stop:step]
word = "Programming"
print(word[0])      # P
print(word[-1])     # g
print(word[0:7])    # Program (stop index is not included)
print(word[3:])     # gramming
print(word[::-1])   # reversed

# f-strings
price = 49.5
qty = 3
print(f"Total: {price * qty:.2f}")
print(f"|{'left':<10}|{'right':>10}|{'center':^10}|")

print("-" * 30)

# ---- unicode ----
text = "café"
print(len(text))                  # 4 characters
print(text.encode("utf-8"))       # but 5 bytes, é takes 2 bytes
print(len(text.encode("utf-8")))
print(ord("A"), chr(65))          # every character has a number
print(ord("₹"))                   # rupee sign is 8377
