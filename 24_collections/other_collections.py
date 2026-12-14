# Topic 24 - more from collections: namedtuple, deque, and more Counter / defaultdict

from collections import Counter, defaultdict, deque, namedtuple

# ---- namedtuple: a tuple where every position has a name ----
Student = namedtuple("Student", ["name", "city", "marks"])

riya = Student("Riya", "Surat", 88)
print(riya)
print(riya.name, riya.marks)     # by name, easier to read than riya[0], riya[2]
print(riya[0])                   # still works like a normal tuple
name, city, marks = riya         # unpacking works too
try:
    riya.marks = 95              # can't change it, same as a tuple
except AttributeError as e:
    print("Error:", e)

print("-" * 40)

# ---- deque: fast add and remove at BOTH ends ----
# list.pop(0) and list.insert(0, x) are slow for big lists, deque.popleft() is fast
queue = deque(["Amit", "Riya"])
queue.append("Karan")            # joins at the back
queue.appendleft("Neha")         # goes to the front
print("Queue:", list(queue))
print("Serving:", queue.popleft())
print("Still waiting:", list(queue))

# maxlen keeps only the last N items, old ones fall out by themselves
recent_searches = deque(maxlen=3)
for search in ["python", "fastapi", "mongodb", "docker", "react"]:
    recent_searches.append(search)
print("Last 3 searches:", list(recent_searches))

print("-" * 40)

# ---- Counter: skill counts in job posts ----
job_posts = [
    ["python", "fastapi", "mongodb"],
    ["python", "django", "sql"],
    ["react", "node", "mongodb"],
    ["python", "fastapi", "docker"],
]

skill_counts = Counter()
for skills in job_posts:
    skill_counts.update(skills)      # adds 1 for every skill in the list

print("Most asked skills:", skill_counts.most_common(3))

my_skills = {"python", "sql", "react"}
missing = [skill for skill, count in skill_counts.most_common() if skill not in my_skills]
print("Skills I should learn next:", missing[:3])

print("-" * 40)

# ---- defaultdict(int) for counting ----
letter_count = defaultdict(int)       # missing key starts at 0
for letter in "banana":
    letter_count[letter] += 1
print(dict(letter_count))
