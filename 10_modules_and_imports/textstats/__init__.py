# This file makes the "textstats" folder a package.
# It runs once, the first time the package is imported.
# I import the main functions here so in other files I can write
#   from textstats import count_words
# instead of
#   from textstats.words import count_words

from .words import count_words, longest_word
from .lines import count_lines, count_empty_lines
