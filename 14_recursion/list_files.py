# Topic 14 - List every file in a folder tree (recursion)
# Usage:  python list_files.py ..        (lists the whole demo project)
#         python list_files.py some/folder

import os
import sys

SKIP = {"venv", "__pycache__", ".git", ".vscode"}


def list_files(folder, level=0):
    count = 0
    for name in sorted(os.listdir(folder)):
        if name in SKIP:
            continue

        path = os.path.join(folder, name)
        indent = "    " * level

        if os.path.isdir(path):
            print(f"{indent}[{name}]")
            count += list_files(path, level + 1)    # go inside the folder
        else:
            print(f"{indent}{name}")
            count += 1                              # base case: it's a file

    return count


if len(sys.argv) > 1:
    start_folder = sys.argv[1]
else:
    start_folder = "."

total = list_files(start_folder)
print()
print("Total files:", total)
