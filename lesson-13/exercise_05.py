import ast
from pathlib import Path

files = sorted(Path("phases").glob("*/*/code/*.py"))
counts = {"ListComp": 0, "Yield": 0, "With": 0}
for path in files:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    nodes = list(ast.walk(tree))
    if any(isinstance(node, ast.ListComp) for node in nodes):
        counts["ListComp"] += 1
    if any(isinstance(node, ast.Yield) for node in nodes):
        counts["Yield"] += 1
    if any(isinstance(node, ast.With) for node in nodes):
        counts["With"] += 1

total = len(files)
print("files scanned:", total)
for name, count in counts.items():
    print(name, count, f"{count / total:.0%}")
