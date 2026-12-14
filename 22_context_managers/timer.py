# Topic 22 - Context managers
# "with" runs setup at the start and cleanup at the end, even when there is an error.
# with open(...) as f: is the one I already used, it closes the file for me.

import time
from contextlib import contextmanager


# ---- 1. Timer as a class ----
class Timer:
    def __init__(self, name):
        self.name = name
        self.elapsed = 0

    def __enter__(self):
        # runs at the start of the with block
        self.start = time.perf_counter()
        return self          # this is what "as t" gets

    def __exit__(self, exc_type, exc_value, traceback):
        # runs at the end, ALWAYS, even if the block raised an error
        # if there was an error, exc_type has its type, otherwise it's None
        self.elapsed = time.perf_counter() - self.start
        if exc_type is None:
            print(f"[Timer] {self.name} took {self.elapsed:.3f} sec")
        else:
            print(f"[Timer] {self.name} stopped by {exc_type.__name__} after {self.elapsed:.3f} sec")
        return False         # False = don't hide the error, let it go up


# ---- 2. the same Timer with @contextmanager ----
@contextmanager
def timer(name):
    start = time.perf_counter()        # before yield = like __enter__
    try:
        yield                          # the with block runs here
    finally:
        # finally = like __exit__, runs even if the block raised an error
        seconds = time.perf_counter() - start
        print(f"[timer] {name} took {seconds:.3f} sec")


print("Class version:")
with Timer("sleep 0.3 sec") as t:
    time.sleep(0.3)
print("time saved in t.elapsed:", round(t.elapsed, 2))
print()

print("Class version with an error:")
try:
    with Timer("divide"):
        time.sleep(0.1)
        result = 10 / 0
        print("this line never runs")
except ZeroDivisionError as e:
    print("Caught outside:", e)
print()

print("@contextmanager version:")
with timer("sum of 1 million numbers"):
    total = sum(range(1_000_000))
print()

print("@contextmanager version with an error:")
try:
    with timer("convert text"):
        number = int("abc")
except ValueError as e:
    print("Caught outside:", e)
print()


# ---- easy mistake: no try/finally around yield ----
@contextmanager
def timer_without_finally(name):
    start = time.perf_counter()
    yield
    # when the block raises an error, this line is skipped
    print(f"[timer] {name} took {time.perf_counter() - start:.3f} sec")


print("Without try/finally:")
try:
    with timer_without_finally("convert text"):
        number = int("abc")
except ValueError:
    print("Caught the error, but the timer printed nothing -> cleanup did not run")
