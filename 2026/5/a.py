import sys
from typing import Self

inp = []
inp_file = (
    "input.txt" if len(sys.argv) != 2 or sys.argv[1] != "--sample" else "sample.txt"
)


class Tree:
    root: str
    children: list[Self] | None

    def __init__(self, root: str, children: list[Self] | None = None):
        self.root = root
        self.children = children

    def parse_instr(self, x):
        if self.root == "oct":
            return oct(int(x))[2:] if x != "" else ""
        if self.root == "bksp":
            return x[:-1] if x != "" else ""
        if self.root.find("->") != -1:
            idx = self.root.find("->")
            return x.replace(self.root[:idx], self.root[idx + 2 :]) if x != "" else ""
        if self.root[0] == "/":
            return str(int(x) // int(self.root[1:])) if x != "" else ""
        if self.root[0] == "*":
            return str(int(x) * int(self.root[1:])) if x != "" else ""
        return x + self.root if x != "0" else self.root

    def parse_tree(self, start="0"):
        if self.children is None or len(self.children) == 0:
            x = self.parse_instr(start)
            return set({x})

        results = set()
        root_value = self.parse_instr(start)
        results.add(root_value)
        for child in self.children:
            for e in child.parse_tree(root_value):
                results.add(e)

        return results


max_depth = 3


def construct_trees(inp: list[str], current_tree: Tree, depth=1) -> Tree:
    if depth == max_depth:
        return current_tree

    children: list[Tree] = []
    for button in inp:
        child_tree = Tree(button)
        child_tree = construct_trees(inp, child_tree, depth + 1)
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
    button_tree = construct_trees(inp, button_tree)
    button_results = button_tree.parse_tree()
    for res in button_results:
        results.add(res)

results = [int(x) for x in results if x != ""]
ans = 0
for result in results:
    if result != "":
        ans += int(result)

print(ans)
