"""Functions that work with lines."""

# relative import, the dot means "from the same package".
# Because of this, the file only works when it is imported as part of the package.
# Running it directly (python textstats/lines.py) gives:
#   ImportError: attempted relative import with no known parent package
from .words import count_words


def count_lines(text):
    return len(text.splitlines())


def count_empty_lines(text):
    empty = 0
    for line in text.splitlines():
        if line.strip() == "":
            empty += 1
    return empty


def words_per_line(text):
    result = []
    for line in text.splitlines():
        result.append(count_words(line))
    return result
