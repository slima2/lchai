"""Generate the Springer monograph chapter sources from the thesis LaTeX.

Each thesis chapter is split at its \\section boundaries; the blocks are
re-assembled into book chapters organised by artefact (see BOOK_PLAN).
Generated chapter files are skeletons meant to be edited by hand: the
script refuses to overwrite them unless --force is given.
"""
import re
import shutil
import sys
from pathlib import Path

BOOK = Path(__file__).resolve().parents[1]
THESIS = BOOK.parent
FORCE = "--force" in sys.argv

THESIS_CHAPTERS = {
    1: "ch01_introduction",
    2: "ch02_background",
    3: "ch03_usecase_data",
    4: "ch04_methodology",
    5: "ch05_implementation",
    6: "ch06_evaluation",
    7: "ch07_discussion_conclusion",
}

# (file stem, title, new label, old chapter labels kept as aliases, thesis sections "c.s")
BOOK_PLAN = [
    ("ch01_introduction", "Introduction", "book:introduction", ["ch:introduction"],
     ["1.1", "1.2", "1.6", "1.3", "3.6", "1.4", "3.8", "2.11", "1.5", "1.7"]),
    ("ch02_luad_data", "Lung Adenocarcinoma, Whole-Slide Images and the Data-Scarcity Problem",
     "book:luad", ["ch:usecase", "ch:background"],
     ["2.1", "2.2", "3.1", "3.2", "3.3", "3.4", "3.5", "5.2", "4.1", "2.3", "5.9", "3.9", "2.10", "4.7"]),
    ("ch03_fuzzyarcloss", "Fuzzy Angular-Margin Learning for Growth-Pattern Classification",
     "book:fuzzyarcloss", ["ch:methodology"],
     ["2.4", "2.5", "2.6", "4.2", "5.3", "3.7", "6.1"]),
    ("ch04_mutation_mil", "Pattern-Informed Multiple Instance Learning and Fuzzy Choquet Aggregation for Mutation Prediction",
     "book:mil", ["ch:evaluation"],
     ["2.7", "2.8", "2.12", "4.3", "4.4", "5.4", "5.5", "6.2", "6.3"]),
    ("ch05_interpretability", "Interpretability: Locating the Morphological Signal",
     "book:interpretability", [],
     ["2.9", "4.5", "6.4"]),
    ("ch06_lchai_system", "The LCHAI System: From Model Output to Clinical Explanation",
     "book:lchai", ["ch:implementation"],
     ["4.6", "5.6", "5.7"]),
    ("ch07_regimes_discussion", "Three Regimes of Translatability: Discussion",
     "book:discussion", ["ch:discussion"],
     ["7.2", "6.6", "6.5", "7.3"]),
    ("ch08_conclusions", "Conclusions and Future Directions",
     "book:conclusions", [],
     ["7.1", "7.4", "7.5"]),
]
APPENDIX_SECTIONS = ["5.1", "5.8"]
REMOVED = ["1.0", "1.8", "2.0", "2.13", "3.0", "3.10", "4.0", "4.8", "5.0", "5.10", "6.0", "6.7", "7.0"]

SECTION_RE = re.compile(r"^\s*\\section\*?(\[[^\]]*\])?\{")
CHAPTER_RE = re.compile(r"^\s*\\chapter\*?(\[[^\]]*\])?\{.*$")


def split_chapter(num, stem):
    lines = (THESIS / "chapters" / f"{stem}.tex").read_text(encoding="utf-8").splitlines(keepends=True)
    starts = [i for i, l in enumerate(lines) if SECTION_RE.match(l)]
    # a section's leading comment rule (% ====) belongs to it, not to the previous block
    adj = []
    for s in starts:
        k = s
        while k > 0 and lines[k - 1].lstrip().startswith("%"):
            k -= 1
        adj.append(k)
    blocks = {}
    pre = "".join(lines[: adj[0]])
    pre = CHAPTER_RE.sub("", pre, count=1)
    pre = re.sub(r"\\label\{ch:[^}]+\}", "", pre, count=1)
    blocks[f"{num}.0"] = pre
    for k, s in enumerate(adj):
        end = adj[k + 1] if k + 1 < len(adj) else len(lines)
        blocks[f"{num}.{k + 1}"] = "".join(lines[s:end])
    return blocks


def bookify(text):
    text = re.sub(r"\bthis thesis\b", "this book", text)
    text = re.sub(r"\bThis thesis\b", "This book", text)
    text = re.sub(r"\bthe thesis(?!\s+(committee|defen[cs]e|examin|supervis|jury))\b", "the book", text)
    text = re.sub(r"\bThe thesis(?!\s+(committee|defen[cs]e|examin|supervis|jury))\b", "The book", text)
    text = re.sub(r"\bof the Thesis\b", "of the Book", text)
    text = text.replace("Limitations of the Book", "Limitations of This Work")
    return text


def write(path, content):
    if path.exists() and not FORCE:
        print(f"  skip (exists): {path.relative_to(BOOK)}")
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    print(f"  wrote {path.relative_to(BOOK)}")


def main():
    blocks = {}
    titles = {}
    for num, stem in THESIS_CHAPTERS.items():
        b = split_chapter(num, stem)
        blocks.update(b)
        for key, txt in b.items():
            m = re.search(r"\\section\*?(?:\[[^\]]*\])?\{(.*)\}", txt)
            titles[key] = m.group(1) if m else "(chapter opening text)"

    used = set()
    for stem, title, label, old_labels, keys in BOOK_PLAN:
        intro_file = BOOK / "chapters" / "_intros" / f"{stem}.tex"
        body = [
            f"% Book chapter generated from thesis sections: {', '.join(keys)}\n",
            "% Origin of each section is marked with a  %% FROM THESIS  comment.\n",
            f"\\chapter{{{title}}}\n\\label{{{label}}}\n",
        ]
        body += [f"\\label{{{o}}}% alias kept for cross-references from moved text\n" for o in old_labels]
        body.append(f"\\input{{chapters/_intros/{stem}}}\n\n")
        for k in keys:
            body.append(f"%% FROM THESIS Section {k}: {titles[k]}\n")
            body.append(bookify(blocks[k]).rstrip() + "\n\n")
            used.add(k)
        write(BOOK / "chapters" / f"{stem}.tex", "".join(body))
        if not intro_file.exists():
            write(intro_file, f"\\abstract{{BOOK-TODO: chapter abstract for {title}.}}\n")

    # Appendix A: computational setup + reproducibility + hyperparameters
    app = ["\\chapter{Reproducibility and Computational Setup}\n\\label{app:reproducibility}\n\\label{app:hyperparameters}\n\n"]
    for k in APPENDIX_SECTIONS:
        app.append(f"%% FROM THESIS Section {k}: {titles[k]}\n" + bookify(blocks[k]).rstrip() + "\n\n")
        used.add(k)
    for src in ["appB_reproducibility", "appC_hyperparameters"]:
        t = (THESIS / "appendix" / f"{src}.tex").read_text(encoding="utf-8")
        t = re.sub(r"\\label\{app:[^}]+\}", "", t)
        t = re.sub(r"\\chapter\*?(\[[^\]]*\])?\{", r"\\section{", t)
        t = re.sub(r"\\section\{", r"\\section{", t)
        app.append(f"%% FROM THESIS appendix/{src}.tex\n" + bookify(t).rstrip() + "\n\n")
    write(BOOK / "appendix" / "appA_reproducibility.tex", "".join(app))

    g = (THESIS / "appendix" / "appA_glossary.tex").read_text(encoding="utf-8")
    write(BOOK / "appendix" / "appB_glossary.tex", bookify(g))

    removed = ["% Thesis material NOT included in the book draft (kept for reference; not compiled).\n\n"]
    for k in REMOVED:
        removed.append(f"%% THESIS Section {k}: {titles[k]}\n{blocks[k].rstrip()}\n\n")
        used.add(k)
    write(BOOK / "_removed_from_thesis" / "removed_sections.tex", "".join(removed))
    for f in ["imprimatur.tex", "declaration.tex", "kurzfassung.tex", "resume.tex", "abstract.tex"]:
        src = THESIS / "frontmatter" / f
        if src.exists():
            dst = BOOK / "_removed_from_thesis" / f
            if FORCE or not dst.exists():
                shutil.copy2(src, dst)

    missing = sorted(set(blocks) - used, key=lambda s: tuple(map(int, s.split("."))))
    print("thesis blocks not assigned:", missing or "none")

    bib = THESIS / "references.bib"
    shutil.copy2(bib, BOOK / "references.bib")

    # copy only the figures the book actually references
    alltex = "".join(p.read_text(encoding="utf-8") for p in (BOOK / "chapters").glob("*.tex"))
    alltex += "".join(p.read_text(encoding="utf-8") for p in (BOOK / "appendix").glob("*.tex"))
    refs = set(re.findall(r"\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}", alltex))
    n = 0
    for r in refs:
        cands = [THESIS / r, THESIS / "figures" / r]
        cands += [c.with_suffix(e) for c in list(cands) if not c.suffix for e in (".pdf", ".png", ".jpg", ".jpeg")]
        for c in cands:
            if c.is_file():
                rel = c.relative_to(THESIS)
                dst = BOOK / rel
                dst.parent.mkdir(parents=True, exist_ok=True)
                if not dst.exists() or dst.stat().st_mtime < c.stat().st_mtime:
                    shutil.copy2(c, dst)
                n += 1
                break
        else:
            print("  figure not found:", r)
    print(f"figures copied/checked: {n} of {len(refs)} references")


if __name__ == "__main__":
    main()
