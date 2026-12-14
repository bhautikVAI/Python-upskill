# Topic 23 - Type hints basics
# Hints tell the reader (and VS Code / mypy) what type goes in and what comes out.
# Python itself does NOT check them when the code runs (see wrong_types.py).


def greet(name: str) -> str:
    return f"Hello {name}"


def total_marks(marks: list[int]) -> int:
    return sum(marks)


def count_words(words: list[str]) -> dict[str, int]:
    counts: dict[str, int] = {}
    for word in words:
        counts[word] = counts.get(word, 0) + 1
    return counts


def find_student(students: dict[int, str], student_id: int) -> str | None:
    # str | None means: gives back a str, or None if not found
    return students.get(student_id)


def min_max(numbers: list[float]) -> tuple[float, float]:
    return min(numbers), max(numbers)


def print_report(title: str, lines: list[str], width: int = 30) -> None:
    # -> None because it only prints, it doesn't return anything
    print(title.center(width, "-"))
    for line in lines:
        print(" ", line)


print(greet("Riya"))
print(total_marks([78, 92, 65]))
print(count_words(["red", "blue", "red"]))

students = {1: "Riya", 2: "Amit"}
for student_id in [2, 3]:
    name = find_student(students, student_id)
    if name is None:
        print(f"Student {student_id} not found")
    else:
        print(f"Student {student_id} is {name.upper()}")   # inside else, name is surely a str

print(min_max([4.5, 1.2, 9.8]))
print_report("Report", ["line one", "line two"])

# variables can have hints too
count: int = 0
cities: list[str] = ["Surat", "Rajkot"]
user: dict[str, str | int] = {"name": "Neha", "age": 22}
print(count, cities, user)

# Python keeps the hints on the function, but only as information
print(find_student.__annotations__)

# How I read a signature:
#   def find_student(students: dict[int, str], student_id: int) -> str | None
#   students   = a dict with int keys and str values
#   student_id = an int
#   returns    = a str, or None
