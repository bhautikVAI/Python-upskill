# Python Upskill

My practice code from the Python learning tracker, topics 1 to 25.
Each folder is one topic, with the exercise from the tracker and some small things I tried while learning.

My answers to the "Done when" questions, where each topic is used in CareerPilot, and the resources I read are in [notes.md](notes.md).

## Requirements

- Python 3.10 or newer (topic 3 uses `match`, which was added in 3.10). I used 3.14.
- Only topic 1 needs a package (colorama). Everything else uses only built-in Python.
- Optional: `mypy` to check the type hints in topic 23.

## Getting started

```
git clone https://github.com/bhautikVAI/Python-upskill.git
cd Python-upskill
python --version
```

Go into a topic folder and run the file:

```
cd 03_control_flow
python guess_game.py
```

Topic 1 has its own venv. The venv folder is not in the repo, so make it once from `requirements.txt`:

```
cd 01_running_python
python -m venv venv
venv\Scripts\activate            # Windows (PowerShell / cmd)
source venv/bin/activate         # macOS / Linux
pip install -r requirements.txt
python hello.py
deactivate
```

All my steps for this topic are in [01_running_python/steps.txt](01_running_python/steps.txt).

## Project structure

```
Python-upskill/
├── README.md                  this file
├── notes.md                   "Done when" answers, CareerPilot use, resources
├── 01_running_python/         one folder per topic: NN_topic_name
│   ├── hello.py
│   ├── requirements.txt
│   └── steps.txt
├── 02_strings_and_numbers/
├── ...
└── 25_functools_and_itertools/
```

Not in the repo (see [.gitignore](.gitignore)): the `venv` folder, `__pycache__`,
`big.log` from topic 19 (run `make_log.py` to create it) and the `*_result.txt`
files that topic 9 writes.

## Level 1 - Fundamentals

| #  | Folder | Run | What it shows |
|----|--------|-----|---------------|
| 1  | 01_running_python | `hello.py` | venv, pip, requirements.txt (my steps in `steps.txt`, REPL in `repl_notes.txt`) |
| 2  | 02_strings_and_numbers | `receipt.py`, `practice.py` | f-strings, slicing, why 0.1 + 0.2 != 0.3, Decimal for money |
| 3  | 03_control_flow | `fizzbuzz.py`, `guess_game.py`, `command_parser.py`, `enumerate_zip.py` | if/elif, loops, break/continue, for-else, match |
| 4  | 04_lists_tuples_dicts_sets | `contact_book.py`, `basics.py` | contact book in a dict, set to find duplicate phones, list vs set speed |
| 5  | 05_comprehensions | `comprehensions.py` | 5 loops as comprehensions + 1 where the loop is better |
| 6  | 06_functions | `main.py` (uses `converter.py`) | unit converter module, default and keyword arguments, docstrings |
| 7  | 07_scope | `scope_snippets.py` | 3 surprising scope snippets (LEGB), global and nonlocal |
| 8  | 08_exceptions | `bank_account.py` | custom exception, try/except/else/finally, raise ... from |
| 9  | 09_files | `word_counter.py samples/story.txt` | read line by line, write results to a new file |
| 10 | 10_modules_and_imports | `main.py` | textstats package, `__init__.py`, `if __name__ == "__main__"` |

## Level 2 - Intermediate

| #  | Folder | Run | What it shows |
|----|--------|-----|---------------|
| 11 | 11_functions_in_depth | `functions_in_depth.py` | *args/**kwargs, mutable default bug, keyword-only args, lambda |
| 12 | 12_sorting | `sort_students.py` | sorted vs sort, key, sort by grade then name, itemgetter |
| 13 | 13_references_and_copying | `copy_bug.py` | is vs ==, shallow copy bug, deepcopy fix |
| 14 | 14_recursion | `flatten.py`, `list_files.py ..` | flatten nested list (recursive and loop), folder tree |
| 15 | 15_classes_and_objects | `library.py` | Book, Member, Library, @property, @classmethod, @staticmethod |
| 16 | 16_inheritance_and_composition | `shapes.py`, `composition.py` | abstract Shape, Circle/Rectangle/Square, then composition |
| 17 | 17_special_methods | `playlist.py` | `__len__`, `__contains__`, `__iter__`, `__eq__`, `__lt__` |
| 18 | 18_dataclasses_and_enum | `library_v2.py` | Book and Member as dataclasses, status as Enum, frozen |
| 19 | 19_iterators_and_generators | `make_log.py` then `log_reader.py`, `iterator_basics.py` | generator pipeline on a big log file (1 GB result in `1gb_test.txt`) |
| 20 | 20_decorators | `decorators.py` | functions are objects, decorator by hand and with @, @timed |
| 21 | 21_closures_and_decorators_with_arguments | `closures.py`, `retry.py` | closures, nonlocal, @retry(times=3), functools.wraps |
| 22 | 22_context_managers | `timer.py` | Timer as a class and with @contextmanager, cleanup on errors |
| 23 | 23_type_hints | `main.py`, `hints_practice.py`, `wrong_types.py` | unit converter with hints, list[str], dict[str, int], X \| None |
| 24 | 24_collections | `word_stats.py`, `other_collections.py` | top 10 words with Counter, defaultdict, deque, namedtuple |
| 25 | 25_functools_and_itertools | `fibonacci.py`, `sales_by_month.py`, `other_tools.py` | lru_cache, groupby, partial, reduce, chain, islice |

## A few extra commands

```
# topic 9 - try all three sample files
python word_counter.py samples/story.txt
python word_counter.py samples/empty.txt
python word_counter.py samples/gujarati.txt

# topic 10 - run a module directly (its __name__ is "__main__" now)
python textstats/words.py

# topic 14 - list every file of this project
python list_files.py ..

# topic 19 - make a 1 GB log (takes about 4 minutes)
python make_log.py 25000000

# topic 23 - check the type hints (optional, needs: pip install mypy)
mypy --strict converter.py main.py hints_practice.py
mypy wrong_types.py
```
