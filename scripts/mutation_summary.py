"""Read the unfiltered mutmut result list and enforce the lab threshold."""
import re
import sys
from collections import Counter

count = Counter(re.findall(r"^\s*\S+__mutmut_\d+: ([a-z_]+)\s*$", sys.stdin.read(), re.M))
total = sum(count.values())
if not total:
    raise SystemExit("No mutations measured")
ratio = count["survived"] / total
print(f"Generated: {total}")
for name, value in sorted(count.items()):
    print(f"{name.capitalize()}: {value}")
print(f"Survival rate: {ratio:.2%} (required: < 10%)")
if ratio >= 0.1 or set(count) - {"killed", "survived"}:
    raise SystemExit(1)
