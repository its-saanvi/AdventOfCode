import sys

inp = []
inp_file = (
    "input.txt" if len(sys.argv) != 2 or sys.argv[1] != "--sample" else "sample.txt"
)

with open(inp_file) as f:
    for i, row in enumerate(f.read().splitlines()):
        inp.append([])
        for ch in row:
            inp[i].append(ch)


def count_valid_squares_from_top_left_corner_coords(inp, i, j, x, y):
    ans = 0
    c = 1
    ii = i + c
    jj = j + c
    while i < x and j < y and ii < x and jj < y:
        if inp[ii][j] == "#" and inp[i][jj] == "#" and inp[ii][jj] == "#":
            print(f"Valid square: ({i}, {j}), ({ii}, {j}), ({i}, {jj}), ({ii}, {jj})")
            ans += 1
        c += 1
        ii = i + c
        jj = j + c

    return ans


count_ = 0
for i, row in enumerate(inp):
    for j, ch in enumerate(row):
        if ch == "#":
            count_ += count_valid_squares_from_top_left_corner_coords(
                inp, i, j, len(inp), len(row)
            )

print(count_)
