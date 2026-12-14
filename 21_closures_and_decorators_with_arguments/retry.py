# Topic 21 - Decorator with arguments: @retry(times=3)

import functools
import time


def retry(times=3, delay=0.5):                  # level 1: gets the decorator's arguments
    def decorator(func):                        # level 2: gets the function
        @functools.wraps(func)                  # keeps the real name and docstring
        def wrapper(*args, **kwargs):           # level 3: runs on every call
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    print(f"  try {attempt}/{times} failed: {e}")
                    if attempt == times:
                        raise                   # last try: give the error back to the caller
                    time.sleep(delay)
        return wrapper
    return decorator


# ---- a function that fails 2 times, then works ----
fake_server = ["busy", "busy", "ok"]     # what the "server" answers on each call


@retry(times=3)
def ask_ai(question):
    """Pretend to call an AI API that is sometimes busy."""
    status = fake_server.pop(0)
    if status == "busy":
        raise ConnectionError("server is busy")
    return f"AI answer for: {question}"


print("Calling ask_ai:")
print(ask_ai("What is a closure?"))
print()


# ---- a function that always fails ----
@retry(times=3, delay=0.2)
def read_settings():
    raise FileNotFoundError("settings.json not found")


print("Calling read_settings:")
try:
    read_settings()
except FileNotFoundError as e:
    print("Gave up after 3 tries:", e)
print()


# ---- why functools.wraps ----
def no_wraps(func):
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    return wrapper


@no_wraps
def add(a, b):
    """Add two numbers."""
    return a + b


print("without wraps:", add.__name__, "|", add.__doc__)         # wrapper | None
print("with wraps:   ", ask_ai.__name__, "|", ask_ai.__doc__)   # real name and docstring


# Why 3 nested functions?
# @retry(times=3) is really two steps:
#   decorator = retry(times=3)      -> level 1 runs and remembers times (closure)
#   ask_ai = decorator(ask_ai)      -> level 2 gets the function, returns wrapper
#   ask_ai("...")                   -> level 3 (wrapper) runs on every call
# @timed from topic 20 has no arguments, so it only needed 2 levels: timed(func) -> wrapper
