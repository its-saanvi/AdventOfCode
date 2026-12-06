import sys

inp: dict[int, list[int]] = {}
input_ = len(sys.argv) != 2 or sys.argv[1] != "--sample"
inp_file = "input.txt" if input_ else "sample.txt"

with open(inp_file) as f:
    for line in f.read().splitlines():
        left, right = line.split("-")
        left = int(left)
        rights = [int(x) for x in right.split(",")]
        if left not in inp:
            inp[left] = []
        inp[left].extend(rights)
        for right_num in rights:
            if right_num not in inp:
                inp[right_num] = []
            inp[right_num].append(left)

n = (len(list(filter(lambda x: len(x[1]) < 4, inp.items()))) - 4) // 4 + 2


def check_coord_in_limit(r, c):
    return 0 <= r < n and 0 <= c < n


corner, neighbors = next(filter(lambda x: len(x[1]) == 2, inp.items()))
first_row = [corner]
prev = corner
curr = neighbors[0]
while len(inp[curr]) > 2:
    first_row.append(curr)
    nxt = next(filter(lambda x: x != prev and len(inp[x]) <= 3, inp[curr]))
    curr, prev = nxt, curr

first_row.append(curr)
graph = [first_row]
visited = set(first_row)
for _ in range(n - 1):
    prev_row = graph[-1]
    next_row = []
    for u in prev_row:
        down = next(x for x in inp[u] if x not in visited)
        next_row.append(down)
        visited.add(down)

    graph.append(next_row)

indices = {}
for i, row in enumerate(graph):
    for j, node in enumerate(row):
        if (
            node == 1
            or node == 2
            or node == 3
            or (not input_ and node == 7)
            or (input_ and node == 2026)
        ):
            indices[node] = (i, j)

coord1 = (47, 30) if input_ else (11, 20)
coord2 = (29, 59) if input_ else (10, 22)
coord3 = (56, 35) if input_ else (12, 20)

dx12_mtx = indices[1][0] - indices[2][0]
dy12_mtx = indices[1][1] - indices[2][1]
dx1t_mtx = indices[1][0] - indices[2026 if input_ else 7][0]
dy1t_mtx = indices[1][1] - indices[2026 if input_ else 7][1]
dx12_coord = coord1[0] - coord2[0]
dy12_coord = coord1[1] - coord2[1]

# Only consider rotations and produce the 4 possibilities
if abs(dx12_mtx) == abs(dx12_coord):
    dx1t_coord = abs(dx1t_mtx)
    dy1t_coord = abs(dy1t_mtx)
else:
    dx1t_coord = abs(dy1t_mtx)
    dy1t_coord = abs(dx1t_mtx)

print("Possibilities:\n")
possibilities = [
    (f"{coord1[0]} + {dx1t_coord}", f"{coord1[1]} + {dy1t_coord}"),
    (f"{coord1[0]} - {dx1t_coord}", f"{coord1[1]} + {dy1t_coord}"),
    (f"{coord1[0]} + {dx1t_coord}", f"{coord1[1]} - {dy1t_coord}"),
    (f"{coord1[0]} - {dx1t_coord}", f"{coord1[1]} - {dy1t_coord}"),
]
for possibility in possibilities:
    print(possibility, ": ", f"({eval(possibility[0])}, {eval(possibility[1])})")
