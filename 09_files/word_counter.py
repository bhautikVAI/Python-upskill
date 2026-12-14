# Topic 9 - Files
# Reads any text file and writes the result to a new file.
# Usage:  python word_counter.py samples/story.txt
#    or:  python word_counter.py   (then it asks for the file name)

import os
import string
import sys


def count_file(path):
    line_count = 0
    word_count = 0
    char_count = 0
    word_freq = {}

    # "with" closes the file for me, even if there is an error
    # encoding="utf-8" is needed for non-English text (windows default is different)
    with open(path, "r", encoding="utf-8") as f:
        for line in f:                  # one line at a time, not the whole file
            line_count += 1
            char_count += len(line.rstrip("\n"))

            for word in line.split():
                word = word.strip(string.punctuation).lower()
                if word:
                    word_count += 1
                    word_freq[word] = word_freq.get(word, 0) + 1

    return line_count, word_count, char_count, word_freq


def write_result(path, line_count, word_count, char_count, top_words):
    # samples/story.txt -> samples/story_result.txt
    name, ext = os.path.splitext(path)
    result_path = name + "_result.txt"

    with open(result_path, "w", encoding="utf-8") as f:
        f.write(f"File: {path}\n")
        f.write(f"Lines: {line_count}\n")
        f.write(f"Words: {word_count}\n")
        f.write(f"Characters: {char_count}\n")
        f.write("\nTop words:\n")
        if not top_words:
            f.write("(no words, file is empty)\n")
        for word, count in top_words:
            f.write(f"{word}: {count}\n")

    return result_path


if len(sys.argv) > 1:
    filename = sys.argv[1]
else:
    filename = input("Text file to read: ").strip()

try:
    lines, words, chars, freq = count_file(filename)
except FileNotFoundError:
    print("File not found:", filename)
except UnicodeDecodeError:
    print("This file is not a UTF-8 text file")
else:
    # most used words first, top 5
    top_words = sorted(freq.items(), key=lambda item: item[1], reverse=True)[:5]

    print("Lines:", lines)
    print("Words:", words)
    print("Characters:", chars)
    print("Top words:", top_words)

    result_file = write_result(filename, lines, words, chars, top_words)
    print("Result saved in", result_file)
