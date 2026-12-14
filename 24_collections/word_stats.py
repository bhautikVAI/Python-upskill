# Topic 24 - Exercise: top 10 words with Counter, words grouped by first letter with defaultdict
# Usage:  python word_stats.py              (reads sample.txt)
#         python word_stats.py other.txt

import string
import sys
from collections import Counter, defaultdict

SMALL_WORDS = {"the", "a", "an", "and", "to", "i", "is", "it", "of", "in", "was", "my", "for"}


def read_words(path):
    words = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            for word in line.split():
                word = word.strip(string.punctuation).lower()
                if word:
                    words.append(word)
    return words


if len(sys.argv) > 1:
    path = sys.argv[1]
else:
    path = "sample.txt"

words = read_words(path)
print(f"{path} has {len(words)} words, {len(set(words))} different words")
print()

# ---- counting the old way (like topic 9) ----
counts = {}
for word in words:
    if word in counts:
        counts[word] += 1
    else:
        counts[word] = 1
top_manual = sorted(counts.items(), key=lambda item: item[1], reverse=True)[:10]

# ---- the same thing with Counter: one line ----
word_counts = Counter(words)
top_10 = word_counts.most_common(10)

print("Top 10 words:")
for word, count in top_10:
    print(f"  {word:<10} {count}")
print("Same as the manual loop?", top_manual == top_10)
print()

# small words like "the" and "and" always win, so the same without them
important = Counter(word for word in words if word not in SMALL_WORDS)
print("Top 10 without small words:")
for word, count in important.most_common(10):
    print(f"  {word:<10} {count}")
print()

# a Counter gives 0 for a missing word instead of a KeyError
print("python:", word_counts["python"], "| java:", word_counts["java"])
print()

# ---- group words by first letter ----
# with a normal dict I have to create the list first:
#   if letter not in groups:
#       groups[letter] = []
#   groups[letter].append(word)
# defaultdict(list) creates the empty list by itself for a new key
by_letter = defaultdict(list)
for word in sorted(set(words)):
    by_letter[word[0]].append(word)

print("Words grouped by first letter:")
for letter in sorted(by_letter):
    print(f"  {letter}: {', '.join(by_letter[letter])}")
