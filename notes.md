# My notes

For every topic: where it is used in CareerPilot, my answer to the "Done when" question, and the resource I read.

---

## Level 1 - Fundamentals

### 1. Running Python (Wed 2-Dec)

**Used in CareerPilot:** the api/ venv and requirements

**Done when:** You can explain why every project gets its own venv.

**My answer:** Every project needs its own package versions. If all projects share one Python, upgrading a package for one project can break another one. With a venv per project, `requirements.txt` lists exactly what this project needs and anyone can rebuild it with `pip install -r requirements.txt`. I tested it: `hello.py` works inside the venv, but outside it gives `No module named 'colorama'`.

**Code:** `01_running_python/` (steps.txt, repl_notes.txt, hello.py)

**Resource:** https://docs.python.org/3/tutorial/venv.html

### 2. Strings and numbers (Wed 2-Dec)

**Used in CareerPilot:** all code

**Done when:** Your totals are exact and the columns line up.

**My answer:** Floats are stored in binary, so `0.1 + 0.2` gives `0.30000000000000004`. For money I use `Decimal("28.50")` (made from a string, not a float) so totals are exact. Columns line up with f-string widths like `{name:<18}` and `{price:>8.2f}`, and long names are cut with slicing `name[:17]`.

**Code:** `02_strings_and_numbers/receipt.py`

**Resource:** https://docs.python.org/3/tutorial/introduction.html

### 3. Control flow (Wed 2-Dec)

**Used in CareerPilot:** all code

**Done when:** You use enumerate and zip instead of index counters.

**My answer:** `enumerate()` gives the number and the item together, `zip()` walks over two lists side by side. So I don't need `range(len(...))` and `list[i]`, which is longer and easy to get wrong. Example in `enumerate_zip.py`, old way and new way.

**Code:** `03_control_flow/`

**Resource:** https://docs.python.org/3/tutorial/controlflow.html

### 4. Lists, tuples, dicts and sets (Thu 3-Dec)

**Used in CareerPilot:** all code (MongoDB documents are dicts)

**Done when:** You can say when to use a list, a set or a dict, and why a tuple can be a dict key.

**My answer:**
- list: items in order, duplicates allowed
- set: only unique items, very fast `in` check
- dict: find a value by a key (contact by name)
- tuple: fixed group of values

A tuple can be a dict key because it can't change, so its hash never changes. A list can change, so Python doesn't allow it as a key (`TypeError: unhashable type: 'list'`). In `basics.py` I timed 100 searches: the list is much slower than the set.

**Code:** `04_lists_tuples_dicts_sets/`

**Resource:** https://docs.python.org/3/tutorial/datastructures.html

### 5. Comprehensions (Thu 3-Dec)

**Used in CareerPilot:** all code

**Done when:** You can say when a comprehension hurts readability.

**My answer:** When it has many if/else, nested loops, or needs things like print() inside. Then it becomes one long line that is hard to read. My example is the grades one (A/B/C/Fail), I kept the loop for that.

**Code:** `05_comprehensions/comprehensions.py`

**Resource:** https://docs.python.org/3/tutorial/datastructures.html#list-comprehensions

### 6. Functions (Thu 3-Dec)

**Used in CareerPilot:** all code

**Done when:** Each function does one thing and has a docstring.

**My answer:** In `converter.py` every function does one conversion and returns the result, it does not print. Printing is done in `main.py`. Every function has a docstring, I can read it with `help(converter.c_to_f)` or `converter.c_to_f.__doc__`.

**Code:** `06_functions/`

**Resource:** https://docs.python.org/3/tutorial/controlflow.html#defining-functions

### 7. Scope (Thu 3-Dec)

**Used in CareerPilot:** module-level settings and clients

**Done when:** You can predict what each snippet prints before running it.

**My answer:** Python looks for names in LEGB order: Local, Enclosing, Global, Built-in.
1. Assigning a variable inside a function makes it local for the whole function, so reading it first gives `UnboundLocalError`.
2. A lambda made in a loop looks up `n` when it is called, not when it is made, so all of them use the last value (30, 30, 30).
3. If I name my variable `list`, it hides the built-in `list`, so `list("xyz")` fails.

**Code:** `07_scope/scope_snippets.py`

**Resource:** https://realpython.com/python-scope-legb-rule/

### 8. Exceptions (Fri 4-Dec)

**Used in CareerPilot:** error handling and HTTP errors

**Done when:** You can explain else vs finally, and why a bare except: is a bug.

**My answer:** `else` runs only when the try block had no error. `finally` always runs, error or not (good for cleanup). A bare `except:` catches everything, even typos (`NameError`) and Ctrl+C, so real bugs get hidden behind a wrong message. Always catch the specific error.

**Code:** `08_exceptions/bank_account.py`

**Resource:** https://docs.python.org/3/tutorial/errors.html

### 9. Files (Fri 4-Dec)

**Used in CareerPilot:** resume uploads

**Done when:** Works on an empty file and on a file with non-English text.

**My answer:** Empty file: the loop runs zero times, all counts stay 0, and the result file says "no words". Non-English: I open files with `encoding="utf-8"`, because the Windows default encoding is different and can't read Gujarati. Tested with `samples/gujarati.txt`.

**Code:** `09_files/word_counter.py`

**Resource:** https://docs.python.org/3/tutorial/inputoutput.html#reading-and-writing-files

### 10. Modules and imports (Fri 4-Dec)

**Used in CareerPilot:** the app/ package and routers

**Done when:** You can explain why the same file behaves differently when imported and when run.

**My answer:** When I run a file directly, Python sets its `__name__` to `"__main__"`. When it is imported, `__name__` is the module name, like `"textstats.words"`. So code under `if __name__ == "__main__":` runs only when I run the file directly, not when another file imports it.

**Code:** `10_modules_and_imports/`

**Resource:** https://docs.python.org/3/tutorial/modules.html

---

## Level 2 - Intermediate

### 11. Functions in depth (Mon 7-Dec)

**Used in CareerPilot:** routes, helpers and FastAPI dependencies

**Done when:** You can explain why def f(items=[]) is a bug.

**My answer:** The default list is created only once, when `def` runs, not on every call. So every call shares the same list and items keep piling up. Fix: use `items=None` and make a new list inside the function.

**Code:** `11_functions_in_depth/functions_in_depth.py`

**Resource:** https://docs.python.org/3/tutorial/controlflow.html#more-on-defining-functions

### 12. Sorting (Mon 7-Dec)

**Used in CareerPilot:** ranking job matches

**Done when:** You can sort by any field without writing a loop.

**My answer:** `sorted(students, key=itemgetter("city"))` or `key=lambda s: s["name"]`. For several fields I use a tuple key: `key=lambda s: (-s["grade"], s["name"])`. `sorted()` returns a new list, `list.sort()` changes the list and returns None.

**Code:** `12_sorting/sort_students.py`

**Resource:** https://docs.python.org/3/howto/sorting.html

### 13. References and copying (Mon 7-Dec)

**Used in CareerPilot:** changing documents and AI results safely

**Done when:** You can explain why b = a doesn't copy a list.

**My answer:** `b = a` only gives a second name to the same list object (`a is b` is True). To copy: `a.copy()` makes a new outer list but the inner items are shared, `copy.deepcopy(a)` copies everything, needed for nested lists and dicts.

**Code:** `13_references_and_copying/copy_bug.py`

**Resource:** https://docs.python.org/3/library/copy.html

### 14. Recursion (Tue 8-Dec)

**Used in CareerPilot:** no

**Done when:** You can rewrite the flatten function as a loop and say which version is clearer.

**My answer:** Both versions are in `flatten.py`. The recursive one is clearer for me because the data is nested, so the code looks like the data. The loop version needs a stack. But a loop is better when the nesting is very deep, because recursion stops at about 1000 levels (`RecursionError`).

**Code:** `14_recursion/`

**Resource:** https://realpython.com/python-recursion/

### 15. Classes and objects (Tue 8-Dec)

**Used in CareerPilot:** services and storage classes

**Done when:** You can say what self is and when to use @classmethod.

**My answer:** `self` is the object the method was called on. `book.info()` is the same as `Book.info(book)`. A `@classmethod` gets the class (`cls`) instead of the object, I use it for another way to create objects, like `Book.from_text("Title; Author; ISBN")`.

**Code:** `15_classes_and_objects/library.py`

**Resource:** https://docs.python.org/3/tutorial/classes.html

### 16. Inheritance and composition (Wed 9-Dec)

**Used in CareerPilot:** Pydantic models, local vs S3 storage

**Done when:** You can say when to use inheritance and when to use composition.

**My answer:** Inheritance for "is a": a Square is a Rectangle. Composition for "has a": a ColoredShape has a shape and a color. If I need to mix features (color, border...) composition is easier, otherwise I need a new subclass for every combination.

**Code:** `16_inheritance_and_composition/`

**Resource:** https://docs.python.org/3/library/abc.html

### 17. Special methods (Wed 9-Dec)

**Used in CareerPilot:** no

**Done when:** You can explain how Python turns len(x) into a method call.

**My answer:** `len(x)` calls `x.__len__()`. Same idea for the others: `in` calls `__contains__`, a for loop calls `__iter__`, `==` calls `__eq__`, `sorted()` uses `__lt__`, `print()` uses `__str__`.

**Code:** `17_special_methods/playlist.py`

**Resource:** https://docs.python.org/3/reference/datamodel.html#special-method-names

### 18. dataclasses and Enum (Thu 10-Dec)

**Used in CareerPilot:** task status and type as Enums

**Done when:** You can say what @dataclass writes for you.

**My answer:** It writes `__init__` (from the fields), `__repr__` (nice print) and `__eq__` (compare by values). With `frozen=True` the object can't be changed after it is made. For a list field I need `field(default_factory=list)`, same reason as the mutable default bug.

**Code:** `18_dataclasses_and_enum/library_v2.py`

**Resource:** https://docs.python.org/3/library/dataclasses.html

### 19. Iterators and generators (Thu 10-Dec)

**Used in CareerPilot:** MongoDB cursors, dependencies with yield

**Done when:** Memory use stays flat on a 1 GB file, and you can explain why.

**My answer:** I tested it on a 961 MB log file: peak memory was 155 KB, the same as on a 19 MB file. Each generator handles one line and passes it on, nothing keeps all the lines. `readlines()` keeps every line in a list, so its memory grows with the file (43 MB for the 19 MB file). Full result in `1gb_test.txt`.

**Code:** `19_iterators_and_generators/`

**Resource:** https://docs.python.org/3/howto/functional.html#generators

### 20. Decorators (Fri 11-Dec)

**Used in CareerPilot:** FastAPI routes and auth

**Done when:** You can write a decorator from memory and explain what @ does.

**My answer:** A decorator takes a function and returns a new function (the wrapper) that calls the old one and does something extra. From memory:

```python
def timed(func):
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        print(func.__name__, "took", time.perf_counter() - start)
        return result
    return wrapper
```

Writing `@timed` above `def slow_sum` is the same as writing `slow_sum = timed(slow_sum)` after it. In FastAPI, `@app.get("/jobs")` is a decorator too.

**Code:** `20_decorators/decorators.py`

**Resource:** https://realpython.com/primer-on-python-decorators/

### 21. Closures and decorators with arguments (Fri 11-Dec)

**Used in CareerPilot:** retrying OpenAI calls

**Done when:** You can explain why a decorator with arguments needs three nested functions.

**My answer:** `@retry(times=3)` first CALLS `retry(times=3)`, and that call has to give back a normal decorator. So: level 1 gets the arguments (`times`), level 2 gets the function, level 3 (`wrapper`) runs on every call. The inner levels remember `times` and `func` because they are closures. `@functools.wraps(func)` keeps the real function name and docstring, without it the name becomes "wrapper".

**Code:** `21_closures_and_decorators_with_arguments/`

**Resource:** https://docs.python.org/3/library/functools.html#functools.wraps

### 22. Context managers (Fri 11-Dec)

**Used in CareerPilot:** app startup and shutdown (lifespan)

**Done when:** Cleanup code runs even when the block raises an error.

**My answer:** In the class version `__exit__` always runs, and if there was an error it gets the error type. Returning False lets the error continue up. In the `@contextmanager` version the cleanup has to be inside `try/finally` around `yield`. I tested it: without `finally`, the timer printed nothing when the block raised an error. FastAPI lifespan uses the same idea: startup code before `yield`, shutdown code after it.

**Code:** `22_context_managers/timer.py`

**Resource:** https://docs.python.org/3/library/contextlib.html

### 23. Type hints basics (Mon 14-Dec)

**Used in CareerPilot:** FastAPI and Pydantic rely on them

**Done when:** You can read and write the hints on any function signature.

**My answer:** `def find_student(students: dict[int, str], student_id: int) -> str | None` means: students is a dict with int keys and str values, student_id is an int, and it returns a str or None. Python does not check hints when the code runs (`wrong_types.py` runs fine), but mypy and VS Code do. Every function in my converter has hints, and `mypy --strict` found no issues.

**Code:** `23_type_hints/`

**Resource:** https://mypy.readthedocs.io/en/stable/cheat_sheet_py3.html

### 24. collections (Mon 14-Dec)

**Used in CareerPilot:** skill counts in job match

**Done when:** You can replace a manual counting loop with Counter.

**My answer:** The loop with `if word in counts: counts[word] += 1 else: counts[word] = 1` becomes `Counter(words)`, and `.most_common(10)` gives the top 10. `word_stats.py` checks that both give the same result. Also: `defaultdict(list)` for grouping without checking keys, `deque` for queues and "last N items", `namedtuple` for tuples with names.

**Code:** `24_collections/`

**Resource:** https://docs.python.org/3/library/collections.html

### 25. functools and itertools (Mon 14-Dec)

**Used in CareerPilot:** cached settings with lru_cache

**Done when:** You can explain what lru_cache stores and when it is unsafe.

**My answer:** It stores arguments -> result. When the function is called again with the same arguments, the saved result comes back and the function body doesn't run. `fib_slow(30)` ran 2,692,537 times, the cached `fib(30)` only 31 times. It is unsafe when:

- the data behind it can change (it keeps giving the old answer)
- it returns a list or dict (everyone shares the same cached object)
- the arguments are lists (unhashable, TypeError)
- the function has side effects like sending an email
- `maxsize=None` is used on something with many different arguments (memory keeps growing)

Also learned: `groupby` only groups rows next to each other, so sort by the same key first.

**Code:** `25_functools_and_itertools/`

**Resource:** https://docs.python.org/3/howto/functional.html
