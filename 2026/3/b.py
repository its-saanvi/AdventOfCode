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
    # c = 1
    # ii = i + c
    # jj = j + c
    # while i < x and j < y and ii < x + y and jj < x + y:
    #     if (
    #         ii < x
    #         and jj < y
    #         and inp[i][jj] == "#"
    #         and inp[ii][jj] == "#"
    #     ):
    #         print(f"Valid square: ({i},{j}), ({ii}, {j}), ({i},{jj}), ({ii}, {jj})")
    #         ans += 1
    #
    #     c += 1
    #     ii = i + c
    #     jj = j + c
    #
    for ii in range(i, x):
        for jj in range(j + 1, y):
            if inp[ii][jj] == "#":
                di = ii - i
                dj = jj - j
                corner3i, corner3j = i + dj, j - di
                corner4i, corner4j = corner3i + di, corner3j + dj
                if (
                    0 <= corner3i < x
                    and 0 <= corner3j < y
                    and 0 <= corner4i < x
                    and 0 <= corner4j < y
                    and inp[corner3i][corner3j] == "#"
                    and inp[corner4i][corner4j] == "#"
                ):
                    print(
                        f"Valid square: ({i}, {j}), ({ii}, {jj}), ({corner3i}, {corner3j}), ({corner4i}, {corner4j})"
                    )
                    ans += 1

    return ans


count_ = 0
for i, row in enumerate(inp):
    for j, ch in enumerate(row):
        if ch == "#":
            count_ += count_valid_squares_from_top_left_corner_coords(
                inp, i, j, len(inp), len(row)
            )

print(count_)
