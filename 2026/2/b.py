import sys

inp = []
inp_file = (
    "input.txt" if len(sys.argv) != 2 or sys.argv[1] != "--sample" else "sample.txt"
)

with open(inp_file) as f:
    inp = f.read().strip()

order = "roygbv"
best_cost_order = "rvbgyo"
dist = 0
cur = "r"

inp = sorted(inp, key=lambda x: best_cost_order.index(x))

for c in inp:
    idx = order.find(c)
    cur_idx = order.find(cur)
    if cur_idx < idx:
        dist += idx - cur_idx
    else:
        dist += idx + len(order) - cur_idx
    cur = c

print(dist)
