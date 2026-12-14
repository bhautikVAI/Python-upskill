# Topic 3 - enumerate and zip instead of index counters

students = ["Amit", "Riya", "Karan", "Neha"]
marks = [78, 92, 65, 88]

print("Old way (how I used to write it):")
for i in range(len(students)):
    print(i + 1, students[i], marks[i])

print()
print("Better way with enumerate + zip:")
for num, (name, mark) in enumerate(zip(students, marks), start=1):
    print(num, name, mark)

print()

# while loop with break, find first student below 70
i = 0
while i < len(marks):
    if marks[i] < 70:
        print("First student below 70:", students[i])
        break
    i += 1

# continue skips the rest of the loop for that item
print("Students with 80+ marks:")
for name, mark in zip(students, marks):
    if mark < 80:
        continue
    print(" ", name)
