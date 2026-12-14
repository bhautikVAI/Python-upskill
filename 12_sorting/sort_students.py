# Topic 12 - Sorting

from operator import itemgetter

students = [
    {"name": "Riya", "grade": 88, "city": "Surat"},
    {"name": "Amit", "grade": 92, "city": "Rajkot"},
    {"name": "Karan", "grade": 75, "city": "Ahmedabad"},
    {"name": "Neha", "grade": 88, "city": "Vadodara"},
    {"name": "Zoya", "grade": 92, "city": "Ahmedabad"},
    {"name": "Dev", "grade": 61, "city": "Surat"},
]


def print_students(title, student_list):
    print(title)
    for s in student_list:
        print(f"  {s['name']:<6} {s['grade']:<4} {s['city']}")
    print()


print_students("Original:", students)

# sorted() returns a NEW list, students stays the same
print_students("By name:", sorted(students, key=lambda s: s["name"]))

# highest grade first, and if grades are equal then by name A-Z
# minus sign on the grade makes it go high -> low
ranked = sorted(students, key=lambda s: (-s["grade"], s["name"]))
print_students("Ranking (grade high to low, then name):", ranked)

# same result using itemgetter and sorting two times.
# Python's sort is "stable": equal items keep the order from the first sort
ranked2 = sorted(students, key=itemgetter("name"))
ranked2.sort(key=itemgetter("grade"), reverse=True)
print("Both ways give the same result:", ranked == ranked2)
print()

# sort by any field without writing a loop
print_students("By city, then name:", sorted(students, key=itemgetter("city", "name")))

# list.sort() changes the list itself and returns None
nums = [5, 2, 9, 1]
result = nums.sort()
print("nums after sort():", nums)
print("what sort() returned:", result)   # None, common mistake: nums = nums.sort()
