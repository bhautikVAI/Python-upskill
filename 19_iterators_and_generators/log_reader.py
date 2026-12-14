# Topic 19 - Exercise: generator pipeline for a big log file
# Run make_log.py first to create big.log
#
# Each step is a generator. Only ONE line is in memory at a time:
#   read_lines -> only_errors -> get_message -> count_messages

import os
import sys
import time
import tracemalloc


def read_lines(path):
    with open(path, encoding="utf-8") as f:
        for line in f:
            yield line.rstrip("\n")


def only_errors(lines):
    for line in lines:
        if " ERROR " in line:
            yield line


def get_message(lines):
    # "2026-12-10 10:15:32 ERROR Database timeout" -> "Database timeout"
    for line in lines:
        yield line.split(" ERROR ", 1)[1]


def count_messages(messages):
    counts = {}
    for msg in messages:
        counts[msg] = counts.get(msg, 0) + 1
    return counts


# the "bad" way, to compare: reads the WHOLE file into a list first
def count_errors_readlines(path):
    with open(path, encoding="utf-8") as f:
        all_lines = f.readlines()
    counts = {}
    for line in all_lines:
        if " ERROR " in line:
            msg = line.rstrip("\n").split(" ERROR ", 1)[1]
            counts[msg] = counts.get(msg, 0) + 1
    return counts


if len(sys.argv) > 1:
    path = sys.argv[1]
else:
    path = "big.log"

try:
    # ---- generator pipeline ----
    tracemalloc.start()
    start = time.time()

    lines = read_lines(path)
    errors = only_errors(lines)
    messages = get_message(errors)
    # nothing has been read from the file until this line
    counts = count_messages(messages)

    seconds = time.time() - start
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

except FileNotFoundError:
    print(f"{path} not found, run 'python make_log.py' first")
    sys.exit()

size_mb = os.path.getsize(path) / (1024 * 1024)
print(f"File: {path} ({size_mb:,.0f} MB)")
print()
print("Errors found:")
for msg, count in sorted(counts.items(), key=lambda item: item[1], reverse=True):
    print(f"  {msg:<20} {count:,}")
print(f"  {'TOTAL':<20} {sum(counts.values()):,}")
print()
print(f"Generator way:  peak memory {peak / 1024:.0f} KB, took {seconds:.1f} sec")

# ---- readlines way, only for comparison ----
# skip it for big files, it loads the whole file into RAM (a 1 GB file needs 2+ GB)
if size_mb > 200:
    print("readlines way:  skipped, the file is too big to load into memory at once")
else:
    tracemalloc.start()
    start = time.time()
    counts2 = count_errors_readlines(path)
    seconds = time.time() - start
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    print(f"readlines way:  peak memory {peak / 1024:.0f} KB, took {seconds:.1f} sec")
    print("Same result?", counts == counts2)

# Why the memory stays flat with generators:
# readlines() keeps every line of the file in a list at the same time,
# so a 1 GB file needs more than 1 GB of RAM.
# The generator pipeline asks for one line, checks it, counts it and forgets it,
# then asks for the next one. So the file size doesn't matter.
