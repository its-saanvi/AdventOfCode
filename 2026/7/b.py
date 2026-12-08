import sys
from copy import deepcopy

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
            coords[left.strip()] = (x, y)
        elif right.find("from") != -1:
            dist, relative = (x.strip() for x in right.split("from"))
            dx, dy = (int(x) for x in dist.split(","))
            if left.strip() not in dep_graph:
                dep_graph[left.strip()] = []
            dep_graph[left.strip()].append((relative, (dx, dy)))
        elif right.find("between") != -1:
            idx = right.index("between")
            right = right[idx + len("between") :].strip()
            relative_left, relative_right = (x.strip() for x in right.split("and"))
            if left.strip() not in dep_graph:
                dep_graph[left.strip()] = []
            dep_graph[left.strip()].append((relative_left, relative_right))


def find_order(node, dep):
    # 2 nodes, 0 unknown > 3 nodes, 0 unknown > 2 nodes, 1 unknown > 3 nodes 1 unknown > 3 nodes nodes 2 unknowns > 2 nodes 2 unknowns > 3 nodes 3 unknowns
    knowns = 0
    order = -1
    if node in coords:
        knowns += 1
    if isinstance(dep[1], str):
        nodes = 3
        if dep[0] in coords:
            knowns += 1
        if dep[1] in coords:
            knowns += 1

        if nodes - knowns == 0:
            order = 1
        elif nodes - knowns == 1:
            order = 3
        elif nodes - knowns == 2:
            order = 4
        elif nodes - knowns == 3:
            order = 6

    else:
        nodes = 2
        if dep[0] in coords:
            knowns += 1

        if nodes - knowns == 0:
            order = 0
        elif nodes - knowns == 1:
            order = 2
        elif nodes - knowns == 2:
            order = 5

    return order


dep_graph_with_order = [
    (node, dep, -1) for node, deps in dep_graph.items() for dep in deps
]
indeterminate = []
add_next_iter = []

while True:
    dep_graph_with_order_copy = deepcopy(dep_graph_with_order)
    dep_graph_with_order = []
    for node, dep, order in dep_graph_with_order_copy:
        dep_graph_with_order.append((node, dep, find_order(node, dep)))

    dep_graph_with_order = sorted(dep_graph_with_order, key=lambda x: x[2])
    if len(dep_graph_with_order) == 0:
        break

    node, dep, order = dep_graph_with_order.pop(0)
    for node_, dep_, order_ in add_next_iter:
        dep_graph_with_order.append((node_, dep_, find_order(node_, dep_)))
    add_next_iter = []

    match order:
        case 0:
            # 2 nodes, 0 unknown
            # dep[0] <----dep[1]----> node
            # Both are known so no need to do anything
            pass
        case 1:
            # 3 nodes, 0 unknown
            # All three are known so no need to do anything
            pass
        case 2:
            # 2 nodes, 1 unknown
            # dep[0] <----dep[1]----> node
            if node in coords:
                coords[dep[0]] = (
                    coords[node][0] - dep[1][0],
                    coords[node][1] - dep[1][1],
                )
            else:
                coords[node] = (
                    coords[dep[0]][0] + dep[1][0],
                    coords[dep[0]][1] + dep[1][1],
                )
        case 3:
            # 3 nodes, 1 unknown
            # dep[0] node dep[1]
            if node in coords and dep[0] in coords:
                dx = coords[node][0] - coords[dep[0]][0]
                dy = coords[node][1] - coords[dep[0]][1]
                coords[dep[1]] = (coords[node][0] + dx, coords[node][1] + dy)
            elif node in coords and dep[1] in coords:
                dx = coords[dep[1]][0] - coords[node][0]
                dy = coords[dep[1]][1] - coords[node][1]
                coords[dep[0]] = (coords[node][0] - dx, coords[node][1] - dy)
            else:
                coords[node] = (
                    (coords[dep[0]][0] + coords[dep[1]][0]) // 2,
                    (coords[dep[0]][1] + coords[dep[1]][1]) // 2,
                )
        case 4:
            # 3 nodes, 2 unknowns
            # Get another 3 nodes, 2 unknowns item so that you know exactly 2 nodes at the end:
            if dep[0] in coords:
                # p1 p2 p3 and p2 p3 p4
                # dep[0] node dep[1] and dep1[0] node1 dep1[1]
                p1 = dep[0]
                p2 = node
                p3 = dep[1]
                for node1, dep1, order_ in dep_graph_with_order:
                    if order_ != 4:
                        continue
                    if dep1[0] == p2 and node1 == p3 and dep1[1] in coords:
                        p4 = dep1[1]
                        dx = (coords[p4][0] - coords[p1][0]) // 3
                        dy = (coords[p4][1] - coords[p1][1]) // 3
                        coords[p2] = (coords[p1][0] + dx, coords[p1][1] + dy)
                        coords[p3] = (coords[p2][0] + dx, coords[p2][1] + dy)
                        dep_graph_with_order.remove((node1, dep1, order_))
                        break
                else:
                    if dep[1] in coords:
                        # p1 p2 p3 and p2 p3 p4
                        # dep1[0] node1 dep1[1] and dep[0] node dep[1]
                        p2 = dep[0]
                        p3 = node
                        p4 = dep[1]
                        for node1, dep1, order_ in dep_graph_with_order:
                            if order_ != 4:
                                continue
                            if node1 == p2 and dep1[1] == p3 and dep1[0] in coords:
                                p1 = dep1[0]
                                dx = (coords[p4][0] - coords[p1][0]) // 3
                                dy = (coords[p4][1] - coords[p1][1]) // 3
                                coords[p2] = (coords[p1][0] + dx, coords[p1][1] + dy)
                                coords[p3] = (coords[p2][0] + dx, coords[p2][1] + dy)
                                dep_graph_with_order.remove((node1, dep1, order_))
                                break

                        else:
                            add_next_iter.append((node, dep, order))

        case 5:
            # 2 nodes, 2 unknowns
            pass
        case 6:
            # 3 nodes, 3 unknowns
            pass

print(coords["X"])
