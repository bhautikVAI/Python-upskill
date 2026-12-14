# Topic 10 - Modules and imports
# Run from this folder:  python main.py

import sys

# absolute imports (full path starting from this folder)
import textstats
from textstats import words
from textstats.lines import words_per_line

text = """Python modules are just files.
A package is a folder with modules inside.

The init file runs when the package is imported."""

print("Words:", textstats.count_words(text))
print("Lines:", textstats.count_lines(text))
print("Empty lines:", textstats.count_empty_lines(text))
print("Longest word:", words.longest_word(text))
print("Words per line:", words_per_line(text))

print()
print("__name__ in main.py:", __name__)
print("__name__ of the words module:", words.__name__)

# Python looks for imports in the folders of sys.path, in order.
# The first one is the folder of the script I ran, that's how it finds textstats.
print("First place Python looks for imports:", sys.path[0])
