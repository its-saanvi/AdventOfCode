import sys
from collections import Counter

inp = []
inp_file = (
    "input.txt" if len(sys.argv) != 2 or sys.argv[1] != "--sample" else "sample.txt"
)

with open(inp_file) as f:
    inp = [int(x) for x in f.read().splitlines()]

k = list(dict(Counter(inp).most_common()).keys())

print(k[-1] * k[-2] * k[-3])
