# Topic 23 - Python does NOT check type hints at runtime
# Everything in this file runs without an error, even though some calls
# don't match the hints. A type checker like mypy finds them before running.
#
# To try it:
#   pip install mypy
#   mypy wrong_types.py


def repeat(text: str, times: int) -> str:
    return text * times


def first_word(text: str) -> str | None:
    words = text.split()
    if words:
        return words[0]
    return None


print(repeat("ab", 3))      # ababab, correct use
print(repeat(3, 2))         # 6 -> runs, but I passed an int where a str should go

print(first_word("hello world").upper())   # works here, but would crash for an empty text

age: int = "twenty"         # wrong type, Python doesn't care
print(age)

# What mypy said when I checked this file:
#
# wrong_types.py:22: error: Argument 1 to "repeat" has incompatible type "int"; expected "str"  [arg-type]
# wrong_types.py:24: error: Item "None" of "str | None" has no attribute "upper"  [union-attr]
# wrong_types.py:26: error: Incompatible types in assignment (expression has type "str", variable has type "int")  [assignment]
# Found 3 errors in 1 file (checked 1 source file)
#
# And "mypy --strict converter.py main.py hints_practice.py" said:
# Success: no issues found in 3 source files
