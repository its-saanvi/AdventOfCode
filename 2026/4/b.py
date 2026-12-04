import sys

inp = []
inp_file = (
    "input.txt" if len(sys.argv) != 2 or sys.argv[1] != "--sample" else "sample.txt"
)

with open(inp_file) as f:
    for prob in f.read().splitlines():
        inp.append(prob)


def validate_char(c, s, indices):
    if c == "?":
        seen_char = ""
        for idx in indices:
            if s[idx] != "?":
                if seen_char == "":
                    seen_char = s[idx]
                elif s[idx] != seen_char:
                    return False

    else:
        for ch, i in enumerate(s):
            if ch == c and i not in indices:
                return False

        for idx in indices:
            if s[idx] != c and s[idx] != "?":
                return False

    return True


def construct_and_validate_instruction(
    indices_in_result: dict[str, int], l: int, prob: str
):
    instr = ["?" for _ in range(l)]
    for unq, idx in indices_in_result.items():
        instr[idx] = unq

    for idx, c in enumerate(instr):
        indices = []
        start = idx
        while start <= len(prob) - 1:
            indices.append(start)
            start += l
        if not validate_char(c, prob, indices):
            return False

    return True


def solve(prob: str):
    cost = 0
    unq = set({})
    for c in prob:
        if c != "?":
            unq.add(c)

    if len(unq) == 0:
        return 1

    start = len(unq)
    index_of_unq = {}
    for c in unq:
        index_of_unq[c] = prob.index(c)

    for l in range(start, len(prob) + 1):
        indices_in_result = {}
        for c in unq:
            r = index_of_unq[c] % l
            if r in indices_in_result.values():
                break
            indices_in_result[c] = r
        else:
            if construct_and_validate_instruction(indices_in_result, l, prob):
                cost += l
                break

    if cost == 0:
        cost = len(prob)

    return cost


probb = ""
for prob in inp:
    probb += prob

print(solve(probb))
