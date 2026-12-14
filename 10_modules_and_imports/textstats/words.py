"""Functions that work with words."""

import string


def get_words(text):
    words = []
    for word in text.split():
        word = word.strip(string.punctuation).lower()
        if word:
            words.append(word)
    return words


def count_words(text):
    return len(get_words(text))


def longest_word(text):
    words = get_words(text)
    if not words:
        return ""
    return max(words, key=len)


if __name__ == "__main__":
    # This only runs when I run this file directly:
    #   python textstats/words.py
    # When main.py imports this file, __name__ is "textstats.words", so this part is skipped.
    print("__name__ is:", __name__)
    sample = "Hello world, hello Python!"
    print(get_words(sample))
    print(count_words(sample))
    print(longest_word(sample))
