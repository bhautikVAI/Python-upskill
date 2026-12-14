# Topic 1 - Running Python
# run "pip install -r requirements.txt" first (inside the venv)

import sys

from colorama import Fore, Style, init

init()  # needed for colors on windows

print("Hello from my first venv!")
print("Python version:", sys.version.split()[0])
print("Python is running from:", sys.prefix)

# inside a venv, sys.prefix points to the venv folder
# and sys.base_prefix points to the real python install
if sys.prefix != sys.base_prefix:
    print(Fore.GREEN + "Yes, I am inside a virtual environment" + Style.RESET_ALL)
else:
    print(Fore.RED + "Not inside a virtual environment" + Style.RESET_ALL)
