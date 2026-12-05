import sys
from typing import Self

inp = []
inp_file = (
    "input.txt" if len(sys.argv) != 2 or sys.argv[1] != "--sample" else "sample.txt"
)
sys.setrecursionlimit(10**9)


class Tree:
    root: str
    children: list[Self] | None

    def __init__(self, root: str, children: list[Self] | None = None):
        self.root = root
        self.children = children

    def parse_instr(self, x):
        res = x + self.root if x != "0" else self.root
        if self.root == "oct":
            res = oct(int(x))[2:] if x != "" else ""
        if self.root == "bksp":
            res = x[:-1] if x != "" else ""
        if self.root.find("->") != -1:
            idx = self.root.find("->")
            res = x.replace(self.root[:idx], self.root[idx + 2 :]) if x != "" else ""
        if self.root[0] == "/":
            res = str(int(x) // int(self.root[1:])) if x != "" else ""
        if self.root[0] == "*":
            res = str(int(x) * int(self.root[1:])) if x != "" else ""

        if len(res) > 4:
            return x, True

        return res, False

    def parse_tree(self, start="0"):
        if self.children is None or len(self.children) == 0:
            return set({self.parse_instr(start)[0]})

        results = set()
        root_value, exceeds = self.parse_instr(start)
        if exceeds:
            return set({start})

        results.add(root_value)
        for child in self.children:
            for e in child.parse_tree(root_value):
                results.add(e)

        return results


def construct_trees(
    inp: list[str], current_tree: Tree, seen: set[str], start="0"
) -> Tree | None:
    children: list[Tree] = []
    root_value, exceeds = current_tree.parse_instr(start)
    if exceeds:
        return None

    if root_value in seen:
        return None

    seen.add(root_value)
    for button in inp:
        child_tree = Tree(button)
        child_tree = construct_trees(inp, child_tree, seen, root_value)
        if not child_tree:
            continue
        children.append(child_tree)

    current_tree.children = children
    return current_tree


with open(inp_file) as f:
    buttons = f.read().split(" ")
    for button in buttons:
        parsed_button = ""
        for c in button:
            if c == "[":
                continue
            if c == "]":
                break
            parsed_button += c
        inp.append(parsed_button)

results = set()
for button in inp:
    button_tree = Tree(button)
    button_tree = construct_trees(inp, button_tree, results)
    if not button_tree:
        continue
    button_results = button_tree.parse_tree()
    for res in button_results:
        results.add(res)

results = [int(x) for x in results if x != ""]
ans = 0
for result in results:
    if result != "":
        ans += int(result)

print(ans)
