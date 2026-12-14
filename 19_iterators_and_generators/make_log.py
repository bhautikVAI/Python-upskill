# Makes a big fake log file to test log_reader.py
# Usage:  python make_log.py            (500,000 lines, about 20 MB)
#         python make_log.py 25000000   (about 1 GB, takes about 4 minutes)

import random
import sys

levels = ["INFO", "WARNING", "ERROR"]
messages = {
    "INFO": ["User logged in", "Page loaded", "File uploaded", "Email sent"],
    "WARNING": ["Slow response", "Disk almost full", "Retrying request"],
    "ERROR": ["Database timeout", "File not found", "Payment failed", "Permission denied"],
}

if len(sys.argv) > 1:
    line_count = int(sys.argv[1])
else:
    line_count = 500_000

with open("big.log", "w", encoding="utf-8") as f:
    for i in range(line_count):
        level = random.choices(levels, weights=[75, 15, 10])[0]
        message = random.choice(messages[level])

        hour = (i // 3600) % 24
        minute = (i // 60) % 60
        second = i % 60
        f.write(f"2026-12-10 {hour:02d}:{minute:02d}:{second:02d} {level} {message}\n")

print(f"big.log created with {line_count:,} lines")
