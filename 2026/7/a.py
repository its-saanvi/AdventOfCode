import sys

coords: dict[str, tuple[int, int]] = {}
dep_graph: dict[str, list[tuple[str, tuple[int, int] | str | None]]] = {}
inp_file = (
    "input.txt" if len(sys.argv) != 2 or sys.argv[1] != "--sample" else "sample.txt"
)

with open(inp_file) as f:
    for line in f.read().splitlines():
        left, right = (x.strip() for x in line.split("is"))
        if right.startswith("at"):
            idx = right.index("at")
            right = right[idx + 2 :]
            x, y = (int(a) for a in right.split(","))
            coords[left] = (x, y)
        elif right.find("from") != -1:
            dist, relative = (x.strip() for x in right.split("from"))
            dx, dy = (int(x) for x in dist.split(","))
            if left not in dep_graph:
                dep_graph[left] = []
            dep_graph[left].append((relative, (dx, dy)))
        elif right.find("between") != -1:
            idx = right.index("between")
            right = right[idx + len("between") :].strip()
            relative_left, relative_right = (x.strip() for x in right.split("and"))
            if left not in dep_graph:
                dep_graph[left] = []
            dep_graph[left].append((relative_left, relative_right))


def solve(node):
    dependencies = dep_graph.get(node, None)
    if node in coords or dependencies is None:
        return coords[node]

    for dependency in dependencies:
        if isinstance(dependency[1], str):
            # Between case
            dep_result1 = solve(dependency[0])
            dep_result2 = solve(dependency[1])

            if dep_result1 is None or dep_result2 is None:
                return None

            x = (dep_result1[0] + dep_result2[0]) // 2
            y = (dep_result1[1] + dep_result2[1]) // 2
            return (x, y)

        elif isinstance(dependency[1], tuple):
            # Relative case
            dep_result = solve(dependency[0])

            if dep_result is None:
                return None

            dx, dy = dependency[1]
            x = dep_result[0] + dx
            y = dep_result[1] + dy
            return (x, y)


print(solve("SHOVEL"))
