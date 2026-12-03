"""Print actual source LOC, max callable cyclomatic complexity, and line coverage."""
import ast
import json
import sys
from pathlib import Path

from radon.complexity import cc_visit


def features(source, lines, target=None):
    if target:
        node = next(n for n in ast.parse(source).body
                    if isinstance(n, ast.FunctionDef) and n.name == target)
        source = "\n".join(source.splitlines()[node.lineno - 1:node.end_lineno])
        covered = set(lines["executed_lines"])
        executable = covered.union(lines["missing_lines"])
        selected = {n for n in executable if node.lineno <= n <= node.end_lineno}
        coverage = 100 * len(covered.intersection(selected)) / len(selected)
    else:
        coverage = lines["summary"]["percent_covered"]
    loc = sum(bool(line.strip()) and not line.lstrip().startswith("#")
              for line in source.splitlines())
    blocks = cc_visit(source)
    complexities = [item.complexity for item in blocks if hasattr(item, "lineno") and
                    not hasattr(item, "methods")]
    complexities.extend(method.complexity for item in blocks for method in getattr(item, "methods", []))
    return loc, max(complexities, default=0), f"{coverage:.1f}%"


if __name__ == "__main__":
    data = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))["files"]
    print("| Паттерн | LOC (паттерн / альтерн.) | Max CC | Покрытие строк |")
    print("|---|---:|---:|---:|")
    alt = "src/alternatives.py"
    for label, path, candidate in (
        ("Factory Method", "patterns/creational/factory_method.py", "notify"),
        ("Adapter", "patterns/structural/adapter.py", "pay"),
        ("Strategy", "patterns/behavioral/strategy.py", "ship"),
    ):
        left = features(Path(path).read_text(encoding="utf-8"), data[path])
        right = features(Path(alt).read_text(encoding="utf-8"), data[alt], candidate)
        print(f"| {label} | " + " | ".join(f"{a} / {b}" for a, b in zip(left, right)) + " |")
