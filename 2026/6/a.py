import sys

inp: dict[str, list[str]] = {}
inp_file = (
    "input.txt" if len(sys.argv) != 2 or sys.argv[1] != "--sample" else "sample.txt"
)

with open(inp_file) as f:
    for line in f.read().splitlines():
        left, right = line.split("-")
        rights = right.split(",")
        if left not in inp:
            inp[left] = []
        inp[left].extend(rights)
        for right_num in rights:
            if right_num not in inp:
                inp[right_num] = []
            inp[right_num].append(left)

while len(inp.keys()) != 1:
    queue = sorted(
        filter(lambda x: len(x[1]) < 4, inp.items()), key=lambda x: len(x[1])
    )
    while len(queue) != 0:
        node, neighbors = queue.pop(0)
        for neighbor in neighbors:
            if node in inp[neighbor]:
                inp[neighbor].remove(node)

        inp.pop(node)

print(next(iter(inp.keys())))
