"""Compile book.tex: pdflatex, per-chapter bibtex (chapterbib), makeindex, pdflatex x2."""
import subprocess
import sys
from pathlib import Path

BOOK = Path(__file__).resolve().parents[1]


def run(cmd):
    r = subprocess.run(cmd, cwd=BOOK, capture_output=True, text=True, errors="replace")
    if r.returncode != 0:
        print(f"[{' '.join(cmd)}] exit {r.returncode}")
        print("\n".join(r.stdout.splitlines()[-25:]))
    return r.returncode


def latex():
    return run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "book.tex"])


if latex():
    sys.exit(1)
for aux in sorted(list(BOOK.glob("chapters/*.aux")) + list(BOOK.glob("appendix/*.aux"))):
    if "\\bibdata" in aux.read_text(encoding="utf-8", errors="replace"):
        run(["bibtex", str(aux.relative_to(BOOK).with_suffix("")).replace("\\", "/")])
if (BOOK / "book.idx").exists():
    run(["makeindex", "-s", "svind.ist", "book.idx"])
latex()
sys.exit(latex())
