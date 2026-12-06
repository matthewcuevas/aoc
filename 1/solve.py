from collections import Counter
from heapq import nlargest
from pathlib import Path

input_file = Path(__file__).with_name("input.txt")
identifiers = input_file.read_text(encoding="utf-8").splitlines()

counts = Counter(identifiers)
top_three = nlargest(3, counts.values())

result = 1
for value in top_three:
    result *= value

print(result)
