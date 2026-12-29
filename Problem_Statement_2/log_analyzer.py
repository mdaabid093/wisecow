import re
import sys
from collections import Counter


PATTERN = re.compile(r'^(\S+) .*?"\S+ (\S+)[^"]*" (\d{3})')

if len(sys.argv) != 2:
    sys.exit("Usage: log_analyzer.py <logfile>")

ips, pages = Counter(), Counter()
total = not_found = 0

with open(sys.argv[1], errors="replace") as log:
    for line in log:
        match = PATTERN.match(line)
        if not match:
            continue            # skip lines in another format
        ip, page, status = match.groups()
        total += 1
        ips[ip] += 1
        pages[page] += 1
        if status == "404":
            not_found += 1

print(f"Total requests: {total}")
print(f"404 errors: {not_found}")

print("\nMost requested pages:")
for page, count in pages.most_common(5):
    print(f"  {page}: {count}")

print("\nTop IP addresses:")
for ip, count in ips.most_common(5):
    print(f"  {ip}: {count}")