"""Capture browser screenshots of real repository excerpts and command output.

No image is synthesized from invented outputs. Every console block is filled
by subprocess output; repository excerpts are read from the named source files.
"""
import html
import os
import shlex
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "handoff" / "evidence"
WORK = ROOT / ".evidence-work"
RENDER_PYTHON = os.environ.get("PLAYWRIGHT_PYTHON", "python3")


def capture(name, label, content):
    lines = content.rstrip().splitlines()
    height = max(215, 120 + 20 * len(lines))
    page = WORK / f"{name}.html"
    page.write_text(
        '<!doctype html><meta charset="utf-8"><style>'
        'body{margin:0;padding:24px;color:#dbeafe;background:#0b1220;'
        'font:15px/20px "DejaVu Sans Mono",monospace}'
        'header{margin-bottom:20px;padding:12px 16px;background:#1e293b;'
        'font:bold 16px sans-serif;border-radius:8px;color:#d9f99d}'
        'pre{margin:0;white-space:pre-wrap;overflow-wrap:anywhere}'
        '</style><header>' + html.escape(label) + "</header><pre>" + html.escape(content) + "</pre>",
        encoding="utf-8",
    )
    subprocess.run(
        [RENDER_PYTHON, str(ROOT / "scripts" / "browser_capture.py"),
         str(page), str(OUT / (name + ".png")), str(height)],
        cwd=ROOT, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE,
    )


def command(name, label, args, data=None, suffix=""):
    result = subprocess.run(
        args, cwd=ROOT, env=dict(os.environ, PY_COLORS="0", NO_COLOR="1"),
        input=data, capture_output=True, encoding="utf-8", check=True,
    )
    cmd = ["python" if str(word) == sys.executable else str(word) for word in args]
    transcript = f"$ {shlex.join(cmd)}{suffix}\n{result.stdout}{result.stderr}"
    (OUT / f"{name}.txt").write_text(transcript, encoding="utf-8")
    capture(name, label, transcript)


def excerpt(name, rel, first, last):
    path = ROOT / rel
    text = path.read_text(encoding="utf-8").splitlines()
    capture(name, f"{rel}  |  строки {first}–{last}", "\n".join(
        f"{i:>3}  {line}" for i, line in enumerate(text[first-1:last], first)
    ))


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    WORK.mkdir(exist_ok=True)
    for name, rel, first, last in (
        ("01-factory-code", "patterns/creational/factory_method.py", 29, 47),
        ("03-adapter-code", "patterns/structural/adapter.py", 25, 39),
        ("05-strategy-code", "patterns/behavioral/strategy.py", 11, 34),
    ):
        excerpt(name, rel, first, last)
    for name, title, test in (
        ("02-factory-tests", "Factory Method: фактический запуск тестов", "factory_method"),
        ("04-adapter-tests", "Adapter: фактический запуск тестов", "adapter"),
        ("06-strategy-tests", "Strategy: фактический запуск тестов", "strategy"),
    ):
        command(name, title, [sys.executable, "-m", "pytest", "-q", f"tests/test_{test}.py"])
    command("07-git-graph", "Локальный Git: история коммитов и веток",
            ["git", "log", "--oneline", "--graph", "--all", "--decorate", "--max-count=19"])
    command("08-coverage", "Общий запуск: тесты и покрытие строк",
            [sys.executable, "-m", "pytest", "-q", "--cov=patterns", "--cov-report=term",
             "--cov-fail-under=90"])
    raw = subprocess.check_output(
        [str(Path(sys.executable).parent / "mutmut"), "results", "--all", "true"],
        text=True, cwd=ROOT,
    )
    (OUT / "09-mutmut-results.txt").write_text(raw, encoding="utf-8")
    command("09-mutation", "Mutation testing: измеренный итог Mutmut",
            [sys.executable, "scripts/mutation_summary.py"], data=raw,
            suffix=" < handoff/evidence/09-mutmut-results.txt")
    command("10-checkout", "CLI: оформление заказа на симуляторе",
            [sys.executable, "demo.py", "checkout", "standard", "2", "10", "499.99"])
